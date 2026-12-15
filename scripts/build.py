"""Statischer Build für die Lernplattform 'Evolutionäre Algorithmen'.

Wandelt content/<lang>/** (Markdown-Subset + chapter.json + *.quiz.json)
in eine vollständig statische, mehrsprachige Website unter publish_dir um.

Struktur:
    publish_dir/index.html          -> neutrale Präambel + Sprachwahl
    publish_dir/<lang>/index.html   -> Kursübersicht (Heimatseite der Sprache)
    publish_dir/<lang>/pages/*.html -> Lektionen
    publish_dir/<lang>/assets|data/ -> Framework + Manifest/Quizdaten (pro Sprache)

Keine externen Abhängigkeiten, nur Python-Standardbibliothek.
Aufruf:  python3 scripts/build.py   (aus der Repository-Wurzel)
"""
import html
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Zuordnung Materialquelle -> Zielpfad unter assets/media (nur referenzierte Dateien)
MEDIA_MAP = {
    "ackley.png": "materials/06_Plots/ackley.png",
    "fletcher_powell.png": "materials/06_Plots/fletcher_powell.png",
}

# Vom Projekt selbst erzeugte Abbildungen (werden per :::figure-Komponente inline eingebettet,
# damit sie sich an Hell/Dunkel via CSS-Variablen anpassen)
FIGURES_DIR = os.path.join(ROOT, "figures")

# Anzeigename + ISO-Code für alle im Projekt geplanten Sprachen
LANG_NAMES = {
    "de": "Deutsch",
    "en": "English",
    "fr": "Français",
    "es": "Español",
    "it": "Italiano",
    "pt": "Português",
    "nl": "Nederlands",
    "ru": "Русский",
    "zh": "中文",
    "ja": "日本語",
    "ko": "한국어",
    "pl": "Polski",
    "cs": "Čeština",
    "tr": "Türkçe",
    "ar": "العربية",
    "uk": "Українська",
}

# UI-Texte pro Sprache. Schlüssel mit {visited}/{total}/{correct} werden zur
# Laufzeit (site.js) befüllt; der Rest wird vom Build-Script eingesetzt.
UI_STRINGS = {
    "de": {
        "note_default_title": "Hinweis",
        "runnable_hint": "Code bearbeiten und ausführen (läuft lokal im Browser, ohne JavaScript bleibt der Code als Text sichtbar):",
        "runnable_run": "Ausführen",
        "quiz_heading": "Überprüfe dein Verständnis",
        "quiz_check": "Prüfen",
        "quiz_solution": "Lösung & Erklärung",
        "quiz_correct": "Richtig:",
        "quiz_your_answer": "Ihre Antwort:",
        "quiz_noscript": "JavaScript ist deaktiviert: Die Lösungen sind unten direkt einsehbar. Fortschritt und sofortige Rückmeldung werden ohne JavaScript nicht gespeichert.",
        "skip_to_content": "Zum Inhalt springen",
        "nav_toggle": "Navigation ein-/ausblenden",
        "nav_label": "Kapitelnavigation",
        "breadcrumb_label": "Brotkrumen",
        "pager_label": "Vor/Zurück",
        "progress_title": "Lernfortschritt",
        "progress_label": "Lernfortschritt",
        "progress_placeholder": "– von – Lektionen erledigt",
        "progress_done": "{visited} von {total} Lektionen erledigt",
        "done_mark": "Als erledigt markieren",
        "done_unmark": "Erledigt — anklicken zum Zurücksetzen",
        "quiz_score": "Zwischenstand: {correct} von {total} Fragen richtig beantwortet.",
        "runnable_error": "Fehler: ",
        "runnable_no_output": "(keine Ausgabe)",
        "footer_text": "{module} · {semester} · {author}",
        "lang_label": "Sprache",
        "lang_all": "Alle Sprachen",
        "course_home": "Kursübersicht",
        "machine_translated_badge": "maschinell übersetzt",
        "original_badge": "Originalfassung",
        "creation_notice_title": "Hinweis zur Erstellung",
        "creation_notice_body": "Diese Lernplattform wurde mit Hilfe eines lokal laufenden Sprachmodells erstellt und kann Fehler enthalten. Bitte Informationen kritisch hinterfragen und mit dem Dozenten besprechen.",
        "mt_notice_title": "Maschinell übersetzt",
        "mt_notice_body": "Diese Sprachversion wurde maschinell übersetzt und kann sprachliche Fehler enthalten. Bitte Informationen kritisch hinterfragen und Verbesserungshinweise an den Dozenten senden.",
        "theme_label": "Erscheinungsbild",
        "theme_auto": "Auto",
        "theme_dark": "Dunkel",
        "theme_light": "Hell",
    },
    "en": {
        "note_default_title": "Note",
        "runnable_hint": "Edit and run the code (runs locally in the browser; without JavaScript the code stays visible as text):",
        "runnable_run": "Run",
        "quiz_heading": "Check your understanding",
        "quiz_check": "Check",
        "quiz_solution": "Solution & explanation",
        "quiz_correct": "Correct:",
        "quiz_your_answer": "Your answer:",
        "quiz_noscript": "JavaScript is disabled: the solutions are visible below. Progress and instant feedback are not saved without JavaScript.",
        "skip_to_content": "Skip to content",
        "nav_toggle": "Toggle navigation",
        "nav_label": "Chapter navigation",
        "breadcrumb_label": "Breadcrumb",
        "pager_label": "Previous/next",
        "progress_title": "Learning progress",
        "progress_label": "Learning progress",
        "progress_placeholder": "– of – lessons completed",
        "progress_done": "{visited} of {total} lessons completed",
        "done_mark": "Mark as completed",
        "done_unmark": "Completed — click to reset",
        "quiz_score": "Interim score: {correct} of {total} questions answered correctly.",
        "runnable_error": "Error: ",
        "runnable_no_output": "(no output)",
        "footer_text": "{module} · {semester} · {author}",
        "lang_label": "Language",
        "lang_all": "All languages",
        "course_home": "Course overview",
        "machine_translated_badge": "machine-translated",
        "original_badge": "original version",
        "creation_notice_title": "Note on creation",
        "creation_notice_body": "This learning platform was created with the help of a locally running language model and may contain errors. Please question information critically and discuss it with your lecturer.",
        "mt_notice_title": "Machine-translated",
        "mt_notice_body": "This language version was machine-translated and may contain linguistic errors. Please question information critically and send feedback to the lecturer.",
        "theme_label": "Appearance",
        "theme_auto": "Auto",
        "theme_dark": "Dark",
        "theme_light": "Light",
    },
    "fr": {
        "note_default_title": "Remarque",
        "runnable_hint": "Modifiez et exécutez le code (s'exécute localement dans le navigateur ; sans JavaScript, le code reste visible sous forme de texte) :",
        "runnable_run": "Exécuter",
        "quiz_heading": "Vérifiez votre compréhension",
        "quiz_check": "Vérifier",
        "quiz_solution": "Solution et explication",
        "quiz_correct": "Correct :",
        "quiz_your_answer": "Votre réponse :",
        "quiz_noscript": "JavaScript est désactivé : les solutions sont consultables ci-dessous. La progression et le retour immédiat ne sont pas enregistrés sans JavaScript.",
        "skip_to_content": "Aller au contenu",
        "nav_toggle": "Afficher ou masquer la navigation",
        "nav_label": "Navigation par chapitre",
        "breadcrumb_label": "Fil d'Ariane",
        "pager_label": "Précédent/Suivant",
        "progress_title": "Progression",
        "progress_label": "Progression",
        "progress_placeholder": "– leçons sur – terminées",
        "progress_done": "{visited} leçons sur {total} terminées",
        "done_mark": "Marquer comme terminée",
        "done_unmark": "Terminée — cliquer pour annuler",
        "quiz_score": "Score intermédiaire : {correct} questions sur {total} répondues correctement.",
        "runnable_error": "Erreur : ",
        "runnable_no_output": "(aucune sortie)",
        "footer_text": "{module} · {semester} · {author}",
        "lang_label": "Langue",
        "lang_all": "Toutes les langues",
        "course_home": "Aperçu du cours",
        "machine_translated_badge": "traduit automatiquement",
        "original_badge": "version originale",
        "creation_notice_title": "Remarque sur la création",
        "creation_notice_body": "Cette plateforme a été créée à l'aide d'un modèle de langage fonctionnant localement et peut contenir des erreurs. Veuillez examiner les informations de manière critique et en discuter avec votre enseignant.",
        "mt_notice_title": "Traduction automatique",
        "mt_notice_body": "Cette version linguistique a été traduite automatiquement et peut contenir des erreurs linguistiques. Veuillez examiner les informations de manière critique et envoyer vos remarques à l'enseignant.",
        "theme_label": "Apparence",
        "theme_auto": "Auto",
        "theme_dark": "Sombre",
        "theme_light": "Clair",
    },
    "ru": {
        "note_default_title": "Примечание",
        "runnable_hint": "Отредактируйте и запустите код (выполняется локально в браузере; без JavaScript код остаётся видимым как текст):",
        "runnable_run": "Запустить",
        "quiz_heading": "Проверьте свои знания",
        "quiz_check": "Проверить",
        "quiz_solution": "Решение и объяснение",
        "quiz_correct": "Правильно:",
        "quiz_your_answer": "Ваш ответ:",
        "quiz_noscript": "JavaScript отключён: решения доступны ниже. Прогресс и мгновенная обратная связь без JavaScript не сохраняются.",
        "skip_to_content": "Перейти к содержимому",
        "nav_toggle": "Показать/скрыть навигацию",
        "nav_label": "Навигация по главам",
        "breadcrumb_label": "Навигационная цепочка",
        "pager_label": "Назад/вперёд",
        "progress_title": "Прогресс обучения",
        "progress_label": "Прогресс обучения",
        "progress_placeholder": "– из – выполненных тем",
        "progress_done": "{visited} из {total} тем выполнено",
        "done_mark": "Отметить как выполненное",
        "done_unmark": "Выполнено — нажмите, чтобы сбросить",
        "quiz_score": "Промежуточный результат: {correct} из {total} вопросов отвечено верно.",
        "runnable_error": "Ошибка: ",
        "runnable_no_output": "(нет вывода)",
        "footer_text": "{module} · {semester} · {author}",
        "lang_label": "Язык",
        "lang_all": "Все языки",
        "course_home": "Обзор курса",
        "machine_translated_badge": "машинный перевод",
        "original_badge": "оригинальная версия",
        "creation_notice_title": "Примечание о создании",
        "creation_notice_body": "Эта учебная платформа создана с помощью локально запущенной языковой модели и может содержать ошибки. Пожалуйста, критически относитесь к информации и обсуждайте её с преподавателем.",
        "mt_notice_title": "Машинный перевод",
        "mt_notice_body": "Эта языковая версия переведена автоматически и может содержать языковые ошибки. Пожалуйста, критически относитесь к информации и отправляйте замечания преподавателю.",
        "theme_label": "Оформление",
        "theme_auto": "Авто",
        "theme_dark": "Тёмная",
        "theme_light": "Светлая",
    },
    "uk": {
        "note_default_title": "Примітка",
        "runnable_hint": "Відредагуйте та запустіть код (виконується локально у браузері; без JavaScript код залишається видимим як текст):",
        "runnable_run": "Запустити",
        "quiz_heading": "Перевірте свої знання",
        "quiz_check": "Перевірити",
        "quiz_solution": "Розв'язання та пояснення",
        "quiz_correct": "Правильно:",
        "quiz_your_answer": "Ваша відповідь:",
        "quiz_noscript": "JavaScript вимкнено: розв'язання доступні нижче. Прогрес та миттєвий зворотний зв'язок без JavaScript не зберігаються.",
        "skip_to_content": "Перейти до вмісту",
        "nav_toggle": "Показати/сховати навігацію",
        "nav_label": "Навігація розділами",
        "breadcrumb_label": "Навігаційний ланцюжок",
        "pager_label": "Назад/далі",
        "progress_title": "Прогрес навчання",
        "progress_label": "Прогрес навчання",
        "progress_placeholder": "– з – виконаних тем",
        "progress_done": "{visited} з {total} тем виконано",
        "done_mark": "Позначити як виконане",
        "done_unmark": "Виконано — натисніть, щоб скинути",
        "quiz_score": "Проміжний результат: {correct} з {total} питань відповіено правильно.",
        "runnable_error": "Помилка: ",
        "runnable_no_output": "(немає виводу)",
        "footer_text": "{module} · {semester} · {author}",
        "lang_label": "Мова",
        "lang_all": "Усі мови",
        "course_home": "Огляд курсу",
        "machine_translated_badge": "машинний переклад",
        "original_badge": "оригінальна версія",
        "creation_notice_title": "Примітка про створення",
        "creation_notice_body": "Ця навчальна платформа створена за допомогою локально запущеної мовної моделі та може містити помилки. Будь ласка, критично ставтеся до інформації та обговорюйте її з викладачем.",
        "mt_notice_title": "Машинний переклад",
        "mt_notice_body": "Ця мовна версія перекладена автоматично та може містити мовні помилки. Будь ласка, критично ставтеся до інформації та надсилайте зауваження викладачу.",
        "theme_label": "Оформлення",
        "theme_auto": "Авто",
        "theme_dark": "Темна",
        "theme_light": "Світла",
    },
    "es": {
        "note_default_title": "Nota",
        "runnable_hint": "Edita y ejecuta el código (se ejecuta localmente en el navegador; sin JavaScript el código permanece visible como texto):",
        "runnable_run": "Ejecutar",
        "quiz_heading": "Comprueba lo que has aprendido",
        "quiz_check": "Comprobar",
        "quiz_solution": "Solución y explicación",
        "quiz_correct": "Correcto:",
        "quiz_your_answer": "Tu respuesta:",
        "quiz_noscript": "JavaScript está desactivado: las soluciones se muestran abajo. El progreso y la respuesta inmediata no se guardan sin JavaScript.",
        "skip_to_content": "Ir al contenido",
        "nav_toggle": "Mostrar/ocultar navegación",
        "nav_label": "Navegación por capítulos",
        "breadcrumb_label": "Ruta de navegación",
        "pager_label": "Anterior/siguiente",
        "progress_title": "Progreso de aprendizaje",
        "progress_label": "Progreso de aprendizaje",
        "progress_placeholder": "– de – lecciones completadas",
        "progress_done": "{visited} de {total} lecciones completadas",
        "done_mark": "Marcar como completada",
        "done_unmark": "Completada — haz clic para reiniciar",
        "quiz_score": "Parcial: {correct} de {total} preguntas respondidas correctamente.",
        "runnable_error": "Error: ",
        "runnable_no_output": "(sin salida)",
        "footer_text": "{module} · {semester} · {author}",
        "lang_label": "Idioma",
        "lang_all": "Todos los idiomas",
        "course_home": "Visión general del curso",
        "machine_translated_badge": "traducido automáticamente",
        "original_badge": "versión original",
        "creation_notice_title": "Nota sobre la creación",
        "creation_notice_body": "Esta plataforma de aprendizaje se creó con la ayuda de un modelo de lenguaje que se ejecuta localmente y puede contener errores. Cuestiona la información de forma crítica y consúltala con tu profesor.",
        "mt_notice_title": "Traducción automática",
        "mt_notice_body": "Esta versión fue traducida automáticamente y puede contener errores lingüísticos. Cuestiona la información de forma crítica y envía tus observaciones al profesor.",
        "theme_label": "Apariencia",
        "theme_auto": "Auto",
        "theme_dark": "Oscuro",
        "theme_light": "Claro",
    },
    "it": {
        "note_default_title": "Nota",
        "runnable_hint": "Modifica ed esegui il codice (viene eseguito localmente nel browser; senza JavaScript il codice resta visibile come testo):",
        "runnable_run": "Esegui",
        "quiz_heading": "Verifica le tue conoscenze",
        "quiz_check": "Verifica",
        "quiz_solution": "Soluzione e spiegazione",
        "quiz_correct": "Corretto:",
        "quiz_your_answer": "La tua risposta:",
        "quiz_noscript": "JavaScript è disattivato: le soluzioni sono visibili sotto. I progressi e il feedback immediato non vengono salvati senza JavaScript.",
        "skip_to_content": "Vai al contenuto",
        "nav_toggle": "Mostra/nascondi navigazione",
        "nav_label": "Navigazione capitoli",
        "breadcrumb_label": "Percorso di navigazione",
        "pager_label": "Indietro/avanti",
        "progress_title": "Progresso di apprendimento",
        "progress_label": "Progresso di apprendimento",
        "progress_placeholder": "– di – lezioni completate",
        "progress_done": "{visited} di {total} lezioni completate",
        "done_mark": "Segna come completata",
        "done_unmark": "Completata — clicca per azzerare",
        "quiz_score": "Risultato parziale: {correct} di {total} domande risposte correttamente.",
        "runnable_error": "Errore: ",
        "runnable_no_output": "(nessun output)",
        "footer_text": "{module} · {semester} · {author}",
        "lang_label": "Lingua",
        "lang_all": "Tutte le lingue",
        "course_home": "Panoramica del corso",
        "machine_translated_badge": "tradotto automaticamente",
        "original_badge": "versione originale",
        "creation_notice_title": "Nota sulla creazione",
        "creation_notice_body": "Questa piattaforma didattica è stata creata con l'aiuto di un modello linguistico in esecuzione localmente e può contenere errori. Verifica le informazioni in modo critico e discutile con il docente.",
        "mt_notice_title": "Traduzione automatica",
        "mt_notice_body": "Questa versione è stata tradotta automaticamente e può contenere errori linguistici. Verifica le informazioni in modo critico e invia i tuoi suggerimenti al docente.",
        "theme_label": "Aspetto",
        "theme_auto": "Auto",
        "theme_dark": "Scuro",
        "theme_light": "Chiaro",
    },
    "pt": {
        "note_default_title": "Nota",
        "runnable_hint": "Edite e execute o código (executa localmente no navegador; sem JavaScript o código permanece visível como texto):",
        "runnable_run": "Executar",
        "quiz_heading": "Verifique o que você aprendeu",
        "quiz_check": "Verificar",
        "quiz_solution": "Solução e explicação",
        "quiz_correct": "Correto:",
        "quiz_your_answer": "Sua resposta:",
        "quiz_noscript": "O JavaScript está desativado: as soluções estão visíveis abaixo. O progresso e o retorno imediato não são salvos sem JavaScript.",
        "skip_to_content": "Ir para o conteúdo",
        "nav_toggle": "Mostrar/ocultar navegação",
        "nav_label": "Navegação por capítulos",
        "breadcrumb_label": "Trilha de navegação",
        "pager_label": "Anterior/próximo",
        "progress_title": "Progresso de aprendizado",
        "progress_label": "Progresso de aprendizado",
        "progress_placeholder": "– de – lições concluídas",
        "progress_done": "{visited} de {total} lições concluídas",
        "done_mark": "Marcar como concluída",
        "done_unmark": "Concluída — clique para redefinir",
        "quiz_score": "Parcial: {correct} de {total} perguntas respondidas corretamente.",
        "runnable_error": "Erro: ",
        "runnable_no_output": "(sem saída)",
        "footer_text": "{module} · {semester} · {author}",
        "lang_label": "Idioma",
        "lang_all": "Todos os idiomas",
        "course_home": "Visão geral do curso",
        "machine_translated_badge": "traduzido automaticamente",
        "original_badge": "versão original",
        "creation_notice_title": "Nota sobre a criação",
        "creation_notice_body": "Esta plataforma de aprendizagem foi criada com a ajuda de um modelo de linguagem executado localmente e pode conter erros. Questione as informações criticamente e converse com o professor.",
        "mt_notice_title": "Tradução automática",
        "mt_notice_body": "Esta versão foi traduzida automaticamente e pode conter erros linguísticos. Questione as informações criticamente e envie suas sugestões ao professor.",
        "theme_label": "Aparência",
        "theme_auto": "Auto",
        "theme_dark": "Escuro",
        "theme_light": "Claro",
    },
    "ar": {
        "note_default_title": "ملاحظة",
        "runnable_hint": "عدّل الكود وشغّله (يعمل محليًا في المتصفح؛ بدون جافاسكربت يبقى الكود مرئيًا كنص):",
        "runnable_run": "تشغيل",
        "quiz_heading": "تحقق من فهمك",
        "quiz_check": "تحقّق",
        "quiz_solution": "الحل والشرح",
        "quiz_correct": "صحيح:",
        "quiz_your_answer": "إجابتك:",
        "quiz_noscript": "جافاسكربت معطّلة: الحلول معروضة أدناه. لا يُحفظ التقدم والتغذية الراجعة الفورية بدون جافاسكربت.",
        "skip_to_content": "الانتقال إلى المحتوى",
        "nav_toggle": "إظهار/إخفاء التنقل",
        "nav_label": "التنقل بين الفصول",
        "breadcrumb_label": "مسار التنقل",
        "pager_label": "السابق/التالي",
        "progress_title": "تقدم التعلم",
        "progress_label": "تقدم التعلم",
        "progress_placeholder": "– من – دروس مكتملة",
        "progress_done": "{visited} من {total} دروس مكتملة",
        "done_mark": "وضع علامة كمكتمل",
        "done_unmark": "مكتمل — انقر للتراجع",
        "quiz_score": "نتيجة أولية: {correct} من {total} أسئلة أُجيب عنها بشكل صحيح.",
        "runnable_error": "خطأ: ",
        "runnable_no_output": "(لا توجد مخرجات)",
        "footer_text": "{module} · {semester} · {author}",
        "lang_label": "اللغة",
        "lang_all": "جميع اللغات",
        "course_home": "نظرة عامة على المقرر",
        "machine_translated_badge": "مترجم آليًا",
        "original_badge": "النسخة الأصلية",
        "creation_notice_title": "ملاحظة حول الإنشاء",
        "creation_notice_body": "تم إنشاء منصة التعلم هذه بمساعدة نموذج لغوي يعمل محليًا وقد تحتوي على أخطاء. يرجى التحقق من المعلومات بشكل نقدي ومناقشتها مع أستاذك.",
        "mt_notice_title": "ترجمة آلية",
        "mt_notice_body": "تمت ترجمة هذه النسخة آليًا وقد تحتوي على أخطاء لغوية. يرجى التحقق من المعلومات بشكل نقدي وإرسال ملاحظاتك إلى الأستاذ.",
        "theme_label": "المظهر",
        "theme_auto": "تلقائي",
        "theme_dark": "داكن",
        "theme_light": "فاتح",
    },
}

# Aktive Sprachtexte (wird pro Sprache gesetzt); Default = default_language
STRINGS = dict(UI_STRINGS["de"])


def set_strings(lang, default_lang="de"):
    global STRINGS
    STRINGS = dict(UI_STRINGS.get(default_lang, UI_STRINGS["de"]))
    STRINGS.update(UI_STRINGS.get(lang, {}))


def t(key):
    return STRINGS.get(key, UI_STRINGS["de"].get(key, key))


def runtime_strings(lang, default_lang="de"):
    """Teilmenge der UI-Texte für site.js (Laufzeit)."""
    base = dict(UI_STRINGS.get(default_lang, {}))
    base.update(UI_STRINGS.get(lang, {}))
    keys = ["progress_done", "done_mark", "done_unmark", "quiz_score",
            "runnable_error", "runnable_no_output",
            "theme_label", "theme_auto", "theme_dark", "theme_light"]
    return {k: base[k] for k in keys if k in base}


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def module_title(config, lang):
    titles = config["module"].get("title", {})
    default = config.get("default_language", "de")
    return titles.get(lang) or titles.get(default) or next(iter(titles.values()), "")


def semester_for(config, lang):
    """Semester-Bezeichnung pro Sprache (config kann Objekt oder String enthalten)."""
    sem = config["module"].get("semester", "")
    if isinstance(sem, dict):
        default = config.get("default_language", "de")
        return sem.get(lang) or sem.get(default) or next(iter(sem.values()), "")
    return sem


def dir_attr_for(lang):
    """RTL-Sprachen bekommen dir=\"rtl\" am <html>-Tag."""
    return ' dir="rtl"' if lang == "ar" else ""


# ---------------------------------------------------------------------------
# Markdown-Subset -> HTML
# ---------------------------------------------------------------------------

ALLOWED_RAW = ["sub", "sup", "br"]


def _protect(text):
    """Inline-Code und erlaubte Raw-Tags durch Platzhalter ersetzen."""
    tokens = []

    def stash(m):
        tokens.append(m.group(0))
        return f"\x00{len(tokens) - 1}\x00"

    # Inline-Code zuerst (darin nichts interpretieren)
    text = re.sub(r"`[^`]*`", stash, text)
    for tag in ALLOWED_RAW:
        text = re.sub(rf"</?{tag}\s*/?>", stash, text)
    return text, tokens


def _restore(text, tokens):
    def unstash(m):
        raw = tokens[int(m.group(1))]
        if raw.startswith("`"):
            return "<code>" + html.escape(raw[1:-1]) + "</code>"
        return raw

    return re.sub(r"\x00(\d+)\x00", unstash, text)


def inline(text):
    """Inline-Markdown: **fett**, *kursiv*, `code`, Bilder, Links, rohe Tags."""
    text, tokens = _protect(text)
    text = html.escape(text, quote=False)
    # Bilder: ![alt](quelle)
    text = re.sub(
        r"!\[([^\]]*)\]\(([^)\s]+)\)",
        lambda m: '<img src="%s" alt="%s" loading="lazy">' % (m.group(2), html.escape(m.group(1), quote=True)),
        text,
    )
    # Links: [text](ziel) — nur relative Ziele erlaubt
    def link(m):
        target = m.group(2)
        if target.startswith(("http://", "https://", "//")):
            raise ValueError(f"Externe Links sind nicht erlaubt: {target}")
        return f'<a href="{target}">{m.group(1)}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    return _restore(text, tokens)


def parse_attrs(s):
    return dict(re.findall(r'(\w+)="([^"]*)"', s))


def convert(markdown):
    lines = markdown.split("\n")
    out = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Komponenten :::name{attrs} ... :::
        m = re.match(r"^:::(\w+)(?:\{([^}]*)\})?\s*$", stripped)
        if m:
            name, attrs = m.group(1), parse_attrs(m.group(2) or "")
            body = []
            i += 1
            while i < n and lines[i].strip() != ":::":
                body.append(lines[i])
                i += 1
            i += 1  # ::: verbrauchen
            out.append(component(name, attrs, "\n".join(body)))
            continue

        # Code-Blöcke
        if stripped.startswith("```"):
            i += 1
            code = []
            while i < n and not lines[i].strip().startswith("```"):
                code.append(html.escape(lines[i], quote=False))
                i += 1
            i += 1
            out.append("<pre><code>" + "\n".join(code) + "</code></pre>")
            continue

        # Überschriften
        m = re.match(r"^(#{2,4})\s+(.*)$", stripped)
        if m:
            level = len(m.group(1))
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1
            continue

        # Horizontale Linie
        if stripped == "---":
            out.append("<hr>")
            i += 1
            continue

        # Tabellen
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            header = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            t_ = ["<table>", "<thead><tr>"]
            t_ += [f"<th>{inline(c)}</th>" for c in header]
            t_.append("</tr></thead><tbody>")
            for row in rows:
                t_.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>")
            t_.append("</tbody></table>")
            out.append("".join(t_))
            continue

        # Listen (eine Ebene)
        if re.match(r"^[-*]\s+", stripped):
            items = []
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                items.append("<li>" + inline(re.sub(r"^[-*]\s+", "", lines[i].strip())) + "</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        if re.match(r"^\d+[.)]\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+[.)]\s+", lines[i].strip()):
                items.append("<li>" + inline(re.sub(r"^\d+[.)]\s+", "", lines[i].strip())) + "</li>")
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue

        # Leerraum
        if not stripped:
            i += 1
            continue

        # Absatz
        para = [stripped]
        i += 1
        while i < n and lines[i].strip() and not re.match(
            r"^(#{2,4}\s|```|:::|\||[-*]\s|\d+[.)]\s|---$)", lines[i].strip()
        ):
            para.append(lines[i].strip())
            i += 1
        out.append("<p>" + inline(" ".join(para)) + "</p>")
    return "\n".join(out)


def component(name, attrs, body):
    if name == "note":
        title = html.escape(attrs.get("title", t("note_default_title")), quote=False)
        return (
            f'<aside class="note"><p class="note-title">{title}</p>'
            + convert(body)
            + "</aside>"
        )
    if name == "runnable":
        lang = attrs.get("lang", "js")
        code = body.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        return (
            f'<div class="runnable" data-lang="{html.escape(lang, quote=True)}">'
            f'<p class="runnable-hint">{html.escape(t("runnable_hint"), quote=False)}</p>'
            f'<textarea class="runnable-input" spellcheck="false" rows="12">{code}</textarea>'
            f'<p><button type="button" class="runnable-run">{html.escape(t("runnable_run"), quote=False)}</button></p>'
            '<pre class="runnable-output" aria-live="polite"></pre>'
            "</div>"
        )
    if name == "video":
        src = attrs.get("file", "")
        caption = html.escape(attrs.get("caption", ""), quote=False)
        return (
            f'<figure class="video"><video controls preload="metadata" src="{html.escape(src, quote=True)}"></video>'
            f'<figcaption>{caption} <a href="{html.escape(src, quote=True)}">Video herunterladen</a></figcaption></figure>'
        )
    if name == "quiz":
        return f'<!--QUIZ:{html.escape(attrs.get("src", ""), quote=True)}-->'
    if name == "figure":
        src = attrs.get("src", "")
        if not src or os.path.basename(src) != src:
            raise ValueError(f"Ungültiger figure-Quellpfad: {src!r}")
        path = os.path.join(FIGURES_DIR, src)
        if not os.path.exists(path):
            raise ValueError(f"Abbildung fehlt: {path}")
        alt = attrs.get("alt", "")
        svg = read(path)
        # Build-Kommentare aus der SVG-Quelle entfernen (unsichtbar, hält die Seite klein)
        svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
        svg = svg.replace(
            "<svg ",
            '<svg role="img" aria-label="%s" ' % html.escape(alt, quote=True),
            1,
        )
        caption = f"<figcaption>{html.escape(alt, quote=False)}</figcaption>" if alt else ""
        return f'<figure class="gen-figure">{svg}{caption}</figure>'
    raise ValueError(f"Unbekannte Komponente: {name}")


# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------


def render_quiz(quiz, slug):
    """Statisches, ohne JS nutzbares Quiz-Markup; JS verbessert es."""
    items_html = []
    for idx, item in enumerate(quiz["items"]):
        parts = [f'<li class="quiz-item" data-index="{idx}">']
        parts.append(f'<p class="quiz-question">{inline(item["question"])}</p>')
        itype = item["type"]
        if itype in ("single-choice", "multiple-choice"):
            multiple = itype == "multiple-choice"
            input_type = "checkbox" if multiple else "radio"
            parts.append('<ul class="quiz-options">')
            for oi, opt in enumerate(item["options"]):
                parts.append(
                    f'<li><label><input type="{input_type}" name="q{slug}-{idx}" value="{oi}">'
                    f"{inline(opt)}</label></li>"
                )
            parts.append("</ul>")
        elif itype == "text":
            parts.append(
                f'<p><label>{html.escape(t("quiz_your_answer"), quote=False)} <input type="text" class="quiz-text" '
                f'data-pattern="{html.escape(item.get("answer_pattern", ""), quote=True)}"></label></p>'
            )
        else:
            raise ValueError(f"Unbekannter Quiz-Typ: {itype}")
        parts.append(f'<p><button type="button" class="quiz-check">{html.escape(t("quiz_check"), quote=False)}</button></p>')
        # Lösung + Erklärung: ohne JS sichtbar (details), mit JS verwaltet der Quiz-Code
        if itype == "text":
            correct_txt = item.get("answer_pattern", "")
        else:
            correct = item["correct"]
            if isinstance(correct, list):
                correct_txt = ", ".join(item["options"][c] for c in correct)
            else:
                correct_txt = item["options"][correct]
        parts.append(
            f'<details class="quiz-solution"><summary>{html.escape(t("quiz_solution"), quote=False)}</summary>'
            f'<p class="quiz-correct"><strong>{html.escape(t("quiz_correct"), quote=False)}</strong> {html.escape(correct_txt, quote=False)}</p>'
            f'<p class="quiz-explanation">{inline(item.get("explanation", ""))}</p>'
            "</details>"
        )
        parts.append("</li>")
        items_html.append("".join(parts))

    # Im <script>-Element ist Inhalt Rohtext: keine Entities, nur "</"-Folgen escapen
    quiz_json = json.dumps(quiz, ensure_ascii=False).replace("</", "<\\/")
    return (
        f'<section class="quiz" data-quiz="{html.escape(slug, quote=True)}">'
        f'<h2>{html.escape(t("quiz_heading"), quote=False)}</h2>'
        f'<script type="application/json" class="quiz-data">{quiz_json}</script>'
        f'<noscript><p class="quiz-noscript">{html.escape(t("quiz_noscript"), quote=False)}</p></noscript>'
        '<div class="quiz-score" hidden></div>'
        '<ol class="quiz-list">' + "".join(items_html) + "</ol>"
        "</section>"
    )


# ---------------------------------------------------------------------------
# Templates
# ---------------------------------------------------------------------------

PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}"{dir_attr}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>(function(){{var d=document.documentElement;d.className+=" js";try{{var t=localStorage.getItem("evo-alg.theme");if(t==="light"||t==="dark")d.setAttribute("data-theme",t);}}catch(e){{}}}})();</script>
<title>{title} — {module_title}</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="{root}assets/css/style.css">
<script id="manifest-data" type="application/json">{manifest}</script>
<script id="ui-strings" type="application/json">{ui_strings}</script>
<script src="{root}assets/js/site.js" defer></script>
</head>
<body>
<a class="skip-link" href="#inhalt">{skip_to_content}</a>
<button type="button" class="nav-toggle" aria-label="{nav_toggle}">☰</button>
<div class="theme-switch theme-switch-corner" data-theme-switch role="group" aria-label="{theme_label}">
<button type="button" data-theme-set="auto" aria-pressed="true">{theme_auto}</button>
<button type="button" data-theme-set="dark" aria-pressed="false">{theme_dark}</button>
<button type="button" data-theme-set="light" aria-pressed="false">{theme_light}</button>
</div>
<div class="layout">
<nav class="sidebar" aria-label="{nav_label}">
<p class="sidebar-module"><a href="{root}index.html">{module_title}</a><br><span class="sidebar-semester">{semester}</span></p>
<p class="progress-indicator" data-progress>{progress_placeholder}</p>
{sidebar}
</nav>
<main class="content" id="inhalt">
<nav class="breadcrumb" aria-label="{breadcrumb_label}">{breadcrumb}</nav>
{lang_switch}
<article>
<h1>{title}</h1>
{body}
<div class="done-box" data-done-toggle hidden><button type="button" class="done-toggle" data-done aria-pressed="false"><span class="done-check" aria-hidden="true">✓</span><span data-done-label></span></button></div>
</article>
<nav class="pager" aria-label="{pager_label}">{pager}</nav>
<footer class="page-footer">
<p>{footer_text}</p>
</footer>
</main>
<aside class="progress-rail" aria-label="{progress_label}">
<div class="progress-rail-inner">
<p class="progress-rail-title">{progress_title}</p>
<div class="progress-bar" role="img" aria-label="{progress_title}"><span class="progress-bar-fill" data-progress-bar></span></div>
<p class="progress-rail-count" data-progress>{progress_placeholder}</p>
</div>
</aside>
</div>
</body>
</html>
"""

HOME_TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}"{dir_attr}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>(function(){{var d=document.documentElement;d.className+=" js";try{{var t=localStorage.getItem("evo-alg.theme");if(t==="light"||t==="dark")d.setAttribute("data-theme",t);}}catch(e){{}}}})();</script>
<title>{module_title} — {semester}</title>
<meta name="description" content="Statische Lernplattform zum Modul {module_title} ({semester}).">
<link rel="stylesheet" href="assets/css/style.css">
<script id="manifest-data" type="application/json">{manifest}</script>
<script id="ui-strings" type="application/json">{ui_strings}</script>
<script src="assets/js/site.js" defer></script>
</head>
<body>
<a class="skip-link" href="#inhalt">{skip_to_content}</a>
<button type="button" class="nav-toggle" aria-label="{nav_toggle}">☰</button>
<div class="theme-switch theme-switch-corner" data-theme-switch role="group" aria-label="{theme_label}">
<button type="button" data-theme-set="auto" aria-pressed="true">{theme_auto}</button>
<button type="button" data-theme-set="dark" aria-pressed="false">{theme_dark}</button>
<button type="button" data-theme-set="light" aria-pressed="false">{theme_light}</button>
</div>
<div class="layout">
<nav class="sidebar" aria-label="{nav_label}">
<p class="sidebar-module"><a href="index.html">{module_title}</a><br><span class="sidebar-semester">{semester}</span></p>
<p class="progress-indicator" data-progress>{progress_placeholder}</p>
{sidebar}
</nav>
<main class="content" id="inhalt">
{lang_switch}
<h1>{module_title}</h1>
<p class="lead">{intro}</p>
{notice}
{chapters}
<footer class="page-footer">
<p>{footer_text}</p>
</footer>
</main>
<aside class="progress-rail" aria-label="{progress_label}">
<div class="progress-rail-inner">
<p class="progress-rail-title">{progress_title}</p>
<div class="progress-bar" role="img" aria-label="{progress_title}"><span class="progress-bar-fill" data-progress-bar></span></div>
<p class="progress-rail-count" data-progress>{progress_placeholder}</p>
</div>
</aside>
</div>
</body>
</html>
"""

PREAMBLE_TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}"{dir_attr}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>(function(){{var d=document.documentElement;d.className+=" js";try{{var t=localStorage.getItem("evo-alg.theme");if(t==="light"||t==="dark")d.setAttribute("data-theme",t);}}catch(e){{}}}})();</script>
<title>{module_title} — {semester}</title>
<meta name="description" content="Statische, mehrsprachige Lernplattform zum Modul {module_title} ({semester}).">
<link rel="stylesheet" href="assets/css/style.css">
<script id="ui-strings" type="application/json">{ui_strings}</script>
<script src="assets/js/site.js" defer></script>
</head>
<body class="preamble-body">
<div class="theme-switch theme-switch-corner" data-theme-switch role="group" aria-label="{theme_label}">
<button type="button" data-theme-set="auto" aria-pressed="true">{theme_auto}</button>
<button type="button" data-theme-set="dark" aria-pressed="false">{theme_dark}</button>
<button type="button" data-theme-set="light" aria-pressed="false">{theme_light}</button>
</div>
<main class="preamble">
<header class="preamble-header">
<p class="preamble-kicker">{semester} · {author}</p>
<h1>{module_title}</h1>
</header>
<p class="lead">{intro}</p>
<nav class="lang-grid" aria-label="{lang_label}">
<p class="lang-grid-title">{lang_label}</p>
<ul class="lang-grid-list">{lang_links}</ul>
</nav>
<aside class="note preamble-note">
<p class="note-title">{note_title}</p>
<p>{llm_body}</p>
<p>{mt_body}</p>
<p>{feedback_body}</p>
</aside>
<footer class="page-footer">
<p>{footer_text}</p>
</footer>
</main>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Bausteine
# ---------------------------------------------------------------------------


def sidebar_html(chapters, active_slug=None, prefix="../", open_chapter_id=None):
    """Einklappbare Kapitel (<details>). Das aktuell offene Kapitel ist expanded."""
    parts = []
    for ci, ch in enumerate(chapters, start=1):
        open_attr = " open" if ch["id"] == open_chapter_id else ""
        parts.append(
            f'<details class="sidebar-group"{open_attr}>'
            f'<summary class="sidebar-chapter"><span class="sidebar-chapter-num">{ci}.</span> {html.escape(ch["title"], quote=False)}</summary>'
        )
        parts.append('<ul class="sidebar-lessons">')
        for li, lesson in enumerate(ch["lessons"], start=1):
            cls = ' class="active"' if lesson["slug"] == active_slug else ""
            parts.append(
                f'<li{cls}><a href="{prefix}pages/{lesson["slug"]}.html">{ci}.{li} {html.escape(lesson["title"], quote=False)}</a></li>'
            )
        parts.append("</ul>")
        parts.append("</details>")
    return "\n".join(parts)


def lang_switch_html(lang, built_langs, kind, slug=None):
    """Sprachumschalter. kind='page' (gleiche Lektion) oder kind='home' (Kursheimat).

    built_langs: Liste von Sprachcodes, die tatsächlich gebaut wurden.
    """
    label = html.escape(t("lang_label"), quote=False)
    links = []
    for other in built_langs:
        if other == lang:
            links.append(f'<span class="lang-current" aria-current="page">{other.upper()}</span>')
        else:
            if kind == "page":
                href = f"../../{other}/pages/{slug}.html"
            else:
                href = f"../{other}/index.html"
            name = LANG_NAMES.get(other, other.upper())
            links.append(f'<a href="{href}" hreflang="{other}" title="{html.escape(name, quote=False)}">{other.upper()}</a>')
    home_href = "../../index.html" if kind == "page" else "../index.html"
    all_link = f'<a class="lang-all" href="{home_href}">{html.escape(t("lang_all"), quote=False)}</a>'
    return (
        f'<nav class="lang-switch" aria-label="{label}">'
        f'<span class="lang-switch-label">{label}</span> '
        + " ".join(links)
        + " "
        + all_link
        + "</nav>"
    )


def build_language(lang, config, site_root):
    """Baut eine Sprache nach site_root/<lang>/. Gibt Info oder None zurück (kein Inhalt)."""
    content_root = os.path.join(ROOT, "content", lang)
    if not os.path.isdir(content_root):
        return None
    # Vollständigkeit prüfen: jedes Kapitel aus chapter_order braucht chapter.json
    for ch_id in config["chapter_order"]:
        if not os.path.exists(os.path.join(content_root, ch_id, "chapter.json")):
            print(f"Überspringe {lang}: Kapitel {ch_id} ohne chapter.json (unvollständig).")
            return None

    set_strings(lang, config.get("default_language", "de"))
    out = os.path.join(site_root, lang)
    m_title = html.escape(module_title(config, lang), quote=False)
    semester = html.escape(semester_for(config, lang), quote=False)
    author = html.escape(config["author"], quote=False)
    footer_text = html.escape(
        t("footer_text").format(module=m_title, semester=semester, author=author), quote=False
    )

    chapters = []
    for ch_id in config["chapter_order"]:
        chapter = json.loads(read(os.path.join(content_root, ch_id, "chapter.json")))
        chapters.append(chapter)

    flat = []
    for ci, ch in enumerate(chapters, start=1):
        for li, lesson in enumerate(ch["lessons"], start=1):
            flat.append(
                {
                    "chapter": ci,
                    "chapter_id": ch["id"],
                    "chapter_title": ch["title"],
                    "number": f"{ci}.{li}",
                    "slug": lesson["slug"],
                    "title": lesson["title"],
                }
            )

    # Manifest pro Sprache: Modultitel/Semester in der jeweiligen Sprache
    manifest_module = dict(config["module"])
    manifest_module["title"] = module_title(config, lang)
    manifest_module["semester"] = semester_for(config, lang)
    manifest = {
        "module": manifest_module,
        "language": lang,
        "chapters": [
            {"id": ch["id"], "title": ch["title"], "lessons": [l["slug"] for l in ch["lessons"]]}
            for ch in chapters
        ],
        "lessons": flat,
    }
    # Eingebettetes Manifest: nur das für site.js Nötige (Fortschritt), damit
    # keine Quelldaten anderer Sprachen im Quelltext der Seite stehen.
    manifest_json = json.dumps(
        {"language": lang, "lessons": [{"slug": l["slug"]} for l in flat]},
        ensure_ascii=False,
    )
    ui_strings_json = json.dumps(runtime_strings(lang, config.get("default_language", "de")), ensure_ascii=False)
    total = len(flat)

    # Medien kopieren (nur referenzierte) + ungenutzte entfernen
    all_md = {}
    for ch in chapters:
        for lesson in ch["lessons"]:
            md_path = os.path.join(content_root, ch["id"], "lessons", lesson["slug"] + ".md")
            all_md[lesson["slug"]] = read(md_path)
    referenced = set()
    for md in all_md.values():
        referenced.update(re.findall(r"\.\./assets/media/([\w.\-]+)", md))
    os.makedirs(os.path.join(out, "assets", "media"), exist_ok=True)
    copied = {}
    for name in sorted(referenced):
        if name not in MEDIA_MAP:
            raise SystemExit(f"Medienreferenz ohne Quelle in MEDIA_MAP: {name}")
        src = os.path.join(ROOT, MEDIA_MAP[name])
        if not os.path.exists(src):
            raise SystemExit(f"Quelldatei fehlt: {src}")
        shutil.copyfile(src, os.path.join(out, "assets", "media", name))
        copied[name] = MEDIA_MAP[name]
    media_dir = os.path.join(out, "assets", "media")
    for existing in os.listdir(media_dir):
        if existing not in referenced:
            os.remove(os.path.join(media_dir, existing))

    # Framework-Dateien
    os.makedirs(os.path.join(out, "assets", "css"), exist_ok=True)
    os.makedirs(os.path.join(out, "assets", "js"), exist_ok=True)
    shutil.copyfile(os.path.join(ROOT, "scripts", "site", "style.css"),
                    os.path.join(out, "assets", "css", "style.css"))
    shutil.copyfile(os.path.join(ROOT, "scripts", "site", "site.js"),
                    os.path.join(out, "assets", "js", "site.js"))

    # Manifest + Quizdaten
    write(os.path.join(out, "data", "manifest.json"), json.dumps(manifest, ensure_ascii=False, indent=2))
    os.makedirs(os.path.join(out, "data", "quiz"), exist_ok=True)

    # Lektionsseiten
    os.makedirs(os.path.join(out, "pages"), exist_ok=True)
    for pos, entry in enumerate(flat):
        ch = next(c for c in chapters if c["id"] == entry["chapter_id"])
        md = all_md[entry["slug"]]
        body = convert(md)

        quiz_path = os.path.join(content_root, ch["id"], "lessons", entry["slug"] + ".quiz.json")
        if os.path.exists(quiz_path):
            quiz = json.loads(read(quiz_path))
            write(os.path.join(out, "data", "quiz", entry["slug"] + ".json"),
                  json.dumps(quiz, ensure_ascii=False, indent=2))
            body = body.replace(
                f'<!--QUIZ:{html.escape(entry["slug"] + ".quiz.json", quote=True)}-->',
                render_quiz(quiz, entry["slug"]),
            )
            body = re.sub(r"<!--QUIZ:[^>]*-->", "", body)

        breadcrumb = (
            f'<a href="../index.html">{m_title}</a> '
            f'<span aria-hidden="true">›</span> {html.escape(entry["chapter_title"], quote=False)} '
            f'<span aria-hidden="true">›</span> <span aria-current="page">{entry["number"]} {html.escape(entry["title"], quote=False)}</span>'
        )

        pager = []
        if pos > 0:
            p = flat[pos - 1]
            pager.append(f'<a class="pager-prev" href="{p["slug"]}.html">← {p["number"]} {html.escape(p["title"], quote=False)}</a>')
        if pos < total - 1:
            nx = flat[pos + 1]
            pager.append(f'<a class="pager-next" href="{nx["slug"]}.html">{nx["number"]} {html.escape(nx["title"], quote=False)} →</a>')

        page = PAGE_TEMPLATE.format(
            lang=lang,
            dir_attr=dir_attr_for(lang),
            title=html.escape(f'{entry["number"]} {entry["title"]}', quote=False),
            module_title=m_title,
            semester=semester,
            description=html.escape(ch.get("description", ""), quote=False),
            root="../",
            manifest=manifest_json,
            ui_strings=ui_strings_json,
            skip_to_content=html.escape(t("skip_to_content"), quote=False),
            nav_toggle=html.escape(t("nav_toggle"), quote=False),
            nav_label=html.escape(t("nav_label"), quote=False),
            breadcrumb_label=html.escape(t("breadcrumb_label"), quote=False),
            pager_label=html.escape(t("pager_label"), quote=False),
            progress_title=html.escape(t("progress_title"), quote=False),
            progress_label=html.escape(t("progress_label"), quote=False),
            progress_placeholder=html.escape(t("progress_placeholder"), quote=False),
            theme_label=html.escape(t("theme_label"), quote=False),
            theme_auto=html.escape(t("theme_auto"), quote=False),
            theme_dark=html.escape(t("theme_dark"), quote=False),
            theme_light=html.escape(t("theme_light"), quote=False),
            sidebar=sidebar_html(chapters, entry["slug"], prefix="../", open_chapter_id=entry["chapter_id"]),
            lang_switch=lang_switch_html(lang, BUILD_LANGS, "page", entry["slug"]),
            breadcrumb=breadcrumb,
            body=body,
            pager="".join(pager),
            footer_text=footer_text,
        )
        write(os.path.join(out, "pages", entry["slug"] + ".html"), page)

    # Veraltete Seiten/Quizdaten in dieser Sprache entfernen
    current = {entry["slug"] for entry in flat}
    for name in os.listdir(os.path.join(out, "pages")):
        if name.endswith(".html") and name[:-5] not in current:
            os.remove(os.path.join(out, "pages", name))
    quiz_dir = os.path.join(out, "data", "quiz")
    if os.path.isdir(quiz_dir):
        for name in os.listdir(quiz_dir):
            if name.endswith(".json") and name[:-5] not in current:
                os.remove(os.path.join(quiz_dir, name))

    # Kurs-Heimatseite (index.html dieser Sprache)
    chapter_cards = []
    for ci, ch in enumerate(chapters, start=1):
        items = []
        for li, lesson in enumerate(ch["lessons"], start=1):
            items.append(
                f'<li><a href="pages/{lesson["slug"]}.html">{ci}.{li} {html.escape(lesson["title"], quote=False)}</a></li>'
            )
        chapter_cards.append(
            f'<section class="chapter-card"><h2>{ci}. {html.escape(ch["title"], quote=False)}</h2>'
            f'<p>{html.escape(ch.get("description", ""), quote=False)}</p>'
            f'<ul>{" ".join(items)}</ul></section>'
        )

    intro = INTROS.get(lang) or INTROS["de"]

    # Kurzer Hinweis (auch auf der Sprach-Heimatseite), vor allem für MT-Versionen
    if lang == config.get("default_language", "de"):
        notice = (
            '<aside class="note"><p class="note-title">'
            f'{html.escape(t("creation_notice_title"), quote=False)}</p>'
            f'<p>{html.escape(t("creation_notice_body"), quote=False)}</p></aside>'
        )
    else:
        notice = (
            '<aside class="note"><p class="note-title">'
            f'{html.escape(t("mt_notice_title"), quote=False)}</p>'
            f'<p>{html.escape(t("mt_notice_body"), quote=False)}</p></aside>'
        )

    home = HOME_TEMPLATE.format(
        lang=lang,
        dir_attr=dir_attr_for(lang),
        module_title=m_title,
        semester=semester,
        footer_text=footer_text,
        manifest=manifest_json,
        ui_strings=ui_strings_json,
        skip_to_content=html.escape(t("skip_to_content"), quote=False),
        nav_toggle=html.escape(t("nav_toggle"), quote=False),
        nav_label=html.escape(t("nav_label"), quote=False),
        progress_title=html.escape(t("progress_title"), quote=False),
        progress_label=html.escape(t("progress_label"), quote=False),
        progress_placeholder=html.escape(t("progress_placeholder"), quote=False),
        theme_label=html.escape(t("theme_label"), quote=False),
        theme_auto=html.escape(t("theme_auto"), quote=False),
        theme_dark=html.escape(t("theme_dark"), quote=False),
        theme_light=html.escape(t("theme_light"), quote=False),
        sidebar=sidebar_html(chapters, None, prefix="", open_chapter_id=None),
        lang_switch=lang_switch_html(lang, BUILD_LANGS, "home"),
        intro=intro,
        notice=notice,
        chapters=" ".join(chapter_cards),
    )
    write(os.path.join(out, "index.html"), home)

    return {
        "lang": lang,
        "title": module_title(config, lang),
        "lessons": total,
        "is_default": lang == config.get("default_language", "de"),
    }


INTROS = {
    "de": (
        "Evolutionäre Algorithmen sind eine faszinierende Klasse von naturinspirierten "
        "Optimierungsverfahren, die sich an der biologischen Evolution orientieren. Diese "
        "Plattform führt durch die Grundprinzipien, die klassischen Varianten, spezielle "
        "Optimierungsprobleme und die Anwendung zum Modul."
    ),
    "en": (
        "Evolutionary algorithms are a fascinating class of nature-inspired optimization "
        "methods oriented on biological evolution. This platform covers the fundamental "
        "principles, the classical variants, special optimization problems, and applications "
        "of the module."
    ),
    "fr": (
        "Les algorithmes évolutionnaires constituent une famille fascinante de méthodes "
        "d'optimisation inspirées de la nature, qui s'inspirent de l'évolution biologique. "
        "Cette plateforme couvre les principes fondamentaux, les variantes classiques, les "
        "problèmes d'optimisation spéciaux et les applications du module."
    ),
    "es": (
        "Los algoritmos evolutivos son una clase fascinante de métodos de optimización "
        "inspirados en la naturaleza, orientados por la evolución biológica. Esta plataforma "
        "recorre los principios fundamentales, las variantes clásicas, los problemas de "
        "optimización especiales y las aplicaciones del módulo."
    ),
    "it": (
        "Gli algoritmi evolutivi sono una classe affascinante di metodi di ottimizzazione "
        "ispirati alla natura, orientati dall'evoluzione biologica. Questa piattaforma "
        "percorre i principi fondamentali, le varianti classiche, i problemi di ottimizzazione "
        "speciali e le applicazioni del modulo."
    ),
    "pt": (
        "Os algoritmos evolutivos são uma classe fascinante de métodos de otimização "
        "inspirados na natureza, orientados pela evolução biológica. Esta plataforma percorre "
        "os princípios fundamentais, as variantes clássicas, os problemas de otimização "
        "especiais e as aplicações do módulo."
    ),
    "ru": (
        "Эволюционные алгоритмы — это увлекательный класс методов оптимизации, "
        "вдохновлённых природой и ориентированных на биологическую эволюцию. Эта платформа "
        "рассматривает основные принципы, классические варианты, специальные задачи "
        "оптимизации и применение в рамках модуля."
    ),
    "uk": (
        "Еволюційні алгоритми — це захопливий клас методів оптимізації, натхненних природою "
        "та орієнтованих на біологічну еволюцію. Ця платформа розглядає основні принципи, "
        "класичні варіанти, спеціальні задачі оптимізації та застосування в межах модуля."
    ),
    "ar": (
        "الخوارزميات التطورية فئة رائعة من طرائق التحسين المستوحاة من الطبيعة، "
        "والموجّهة وفق التطور البيولوجي. تغطي هذه المنصة المبادئ الأساسية والصور "
        "الكلاسيكية ومسائل التحسين الخاصة والتطبيقات المرتبطة بالمقرر الدراسي."
    ),
}

# Sprachcodes, die in diesem Build tatsächlich erzeugt wurden (für den Sprachumschalter)
BUILD_LANGS = []


def build_preamble(config, site_root, built):
    """Neutrale Startseite (Präambel + Sprachwahl) unter site_root/index.html."""
    default = config.get("default_language", "de")
    set_strings(default, default)
    m_title = html.escape(module_title(config, default), quote=False)
    semester = html.escape(semester_for(config, default), quote=False)
    author = html.escape(config["author"], quote=False)

    lang_links = []
    for info in built:
        lang = info["lang"]
        name = html.escape(LANG_NAMES.get(lang, lang.upper()), quote=False)
        badge = t("original_badge") if info["is_default"] else t("machine_translated_badge")
        badge_html = f' <span class="lang-badge">{html.escape(badge, quote=False)}</span>'
        lang_links.append(
            f'<li><a class="lang-card" href="{lang}/index.html" hreflang="{lang}">'
            f'<span class="lang-card-name">{name}</span>'
            f'<span class="lang-card-code">{lang.upper()}</span>{badge_html}</a></li>'
        )

    intro = INTROS.get(default, INTROS["de"])
    # Präambel braucht ihr eigenes CSS und JS unter site/assets/
    os.makedirs(os.path.join(site_root, "assets", "css"), exist_ok=True)
    shutil.copyfile(os.path.join(ROOT, "scripts", "site", "style.css"),
                    os.path.join(site_root, "assets", "css", "style.css"))
    os.makedirs(os.path.join(site_root, "assets", "js"), exist_ok=True)
    shutil.copyfile(os.path.join(ROOT, "scripts", "site", "site.js"),
                    os.path.join(site_root, "assets", "js", "site.js"))
    preamble = PREAMBLE_TEMPLATE.format(
        lang=default,
        dir_attr=dir_attr_for(default),
        module_title=m_title,
        semester=semester,
        author=author,
        intro=intro,
        lang_label=html.escape(t("lang_label"), quote=False),
        theme_label=html.escape(t("theme_label"), quote=False),
        theme_auto=html.escape(t("theme_auto"), quote=False),
        theme_dark=html.escape(t("theme_dark"), quote=False),
        theme_light=html.escape(t("theme_light"), quote=False),
        ui_strings=json.dumps(runtime_strings(default, default), ensure_ascii=False),
        lang_links=" ".join(lang_links),
        note_title=html.escape(t("note_default_title"), quote=False) + " zur Erstellung",
        llm_body=(
            "Diese Lernplattform wurde mit Hilfe eines <strong>lokal laufenden</strong> und "
            "mit <strong>regenerativ erzeugtem Strom</strong> betriebenen Sprachmodell "
            "(LLM <em>Qwen4-35B-A3B</em>) erstellt. Sie kann <strong>Fehler</strong> enthalten. "
            "Bitte hinterfragen Sie alle Informationen kritisch und besprechen Sie sie mit Ihrem Professor."
        ),
        mt_body=(
            "Auch die übrigen Sprachversionen wurden mit diesem LLM erzeugt und können "
            "<strong>sprachliche Fehler</strong> enthalten."
        ),
        feedback_body=(
            'Über Fehler- und Verbesserungshinweise freut sich '
            '<a href="mailto:christian.lins@haw-hamburg.de">Prof. Lins</a> '
            'unter <a href="mailto:christian.lins@haw-hamburg.de">christian.lins@haw-hamburg.de</a> '
            'oder als <a href="https://github.com/chrlns/hawhh-build-evoalg/issues">GitHub-Issue</a>.'
        ),
        footer_text=html.escape(
            t("footer_text").format(module=m_title, semester=semester, author=author), quote=False
        ),
    )
    write(os.path.join(site_root, "index.html"), preamble)


def cleanup_stale(site_root, built_langs):
    """Entfernt alte Strukturen aus Vorläufer-Builds (de lag früher in site/ root).

    Die Präambel nutzt weiterhin site/assets/css/style.css und site/assets/js/site.js
    (Theme-Umschalter); root-level pages/ und data/ sowie assets/media/ sind veraltet
    und werden entfernt.
    """
    for stale in ("pages", "data", os.path.join("assets", "media")):
        p = os.path.join(site_root, stale)
        if os.path.isdir(p):
            shutil.rmtree(p)
            print(f"Entferne veraltete root-Struktur: {stale}/")
    # Sprachverzeichnisse, die nicht (mehr) gebaut wurden
    for name in os.listdir(site_root):
        p = os.path.join(site_root, name)
        if os.path.isdir(p) and name in LANG_NAMES and name not in built_langs:
            shutil.rmtree(p)
            print(f"Entferne veraltetes Sprachverzeichnis: {name}/")


def complete_languages(config):
    """Vorlauf: Sprachcodes mit vollständiger Kapitelstruktur."""
    candidates = []
    for lang in config["languages"]:
        content_root = os.path.join(ROOT, "content", lang)
        if not os.path.isdir(content_root):
            continue
        missing = [
            ch_id for ch_id in config["chapter_order"]
            if not os.path.exists(os.path.join(content_root, ch_id, "chapter.json"))
        ]
        if missing:
            print(f"Überspringe {lang}: unvollständig (fehlt {', '.join(missing)}).")
            continue
        candidates.append(lang)
    return candidates


def build():
    config = json.loads(read(os.path.join(ROOT, "site-config.json")))
    site_root = os.path.join(ROOT, config.get("publish_dir", "site"))

    global BUILD_LANGS
    BUILD_LANGS = complete_languages(config)

    built = []
    for lang in BUILD_LANGS:
        info = build_language(lang, config, site_root)
        if info:
            built.append(info)
            print(f"Gebaut: {lang} ({info['lessons']} Lektionen) -> {lang}/")

    if not built:
        raise SystemExit("Keine Sprache mit vollständigen Inhalten gefunden.")

    build_preamble(config, site_root, built)
    print(f"Präambel geschrieben: index.html ({len(built)} Sprachen: {', '.join(BUILD_LANGS)})")

    cleanup_stale(site_root, BUILD_LANGS)

    print(f"Build abgeschlossen: {len(built)} Sprache(n), {built[0]['lessons']} Lektionen pro Sprache.")


if __name__ == "__main__":
    build()