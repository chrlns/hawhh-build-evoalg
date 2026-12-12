In diesem Aufgabenblatt kombinieren wir evolutionäre Optimierung mit dem Konzept der **Koevolution**: Zwei Populationen entwickeln sich gegenseitig unter Druck — wie ein Wettrüsten (*arms race*).

## Das Szenario: Ein robuster Klassifikator

Gesucht ist ein klassifikatorisches KNN, das Ziffern (0–9) aus Graustufenbildern zuverlässig erkennt — und zwar auch unter verfälschten Bedingungen.

### Population 1: Die Klassifikatoren

- **Zweck:** Ein KNN, das Graustufenbilder (8×8, 16×16 oder 32×32 Pixel) den Ziffern 0–9 zuordnet.
- **Empfohlenes Werkzeug:** `neat-python` (wie in Aufgabenblatt 3) oder ein einfaches MLP mit evolutionär optimierten Gewichten.
- **Eingabe:** Ein 8×8-, 16×16- oder 32×32-Pixel-Graustufenbild.
- **Ausgabe:** Klassifikation (0–9).
- **Ziel:** Maximale Genauigkeit auf den aktuellen Testfällen aus Population B.

### Population 2: Die Testfälle (Adversaries)

- **Repräsentation:** Ein Satz von Parametern zur Bildverfremdung (z. B. `[rotation, noise_level, shift_x, shift_y, contrast]`), die auf ein Basis-Ziffernbild angewendet werden.
- **Ziel:** Die Klassifikatoren sollen *falsch* liegen (Maximierung der Fehlerrate der Agenten).
- **Randbedingung:** Das erzeugte Bild muss für einen Validator (eine einfache Regel oder ein festes Referenznetz) noch als die ursprüngliche Ziffer erkennbar sein.
- **Strafe:** Wenn das Bild für den Validator nicht mehr als die Ziel-Ziffer gilt, erhält der Testfall eine Fitness von 0 (ungültig).

Dies verhindert, dass die Test-Population einfach nur weißes Rauschen erzeugt, was Netze zwar verwirrt, aber kein sinnvoller Test mehr ist.

## Implementierungsaufgaben

### Der koevolutionäre Loop

Implementieren Sie den Hauptalgorithmus basierend auf den Vorlesungsfolien:

1. Initialisieren Sie beide Populationen (P_Netze und P_Tests).
2. Für jede Generation g:
   - Bewerten Sie jedes Netz n aus P_Netze gegen eine Auswahl von Testfällen aus P_Tests. Die Fitness des Netzes ist der Durchschnitt der korrekten Klassifikationen.
   - Bewerten Sie jeden Testfall t aus P_Tests gegen eine Auswahl von Netzen aus P_Netze. Die Fitness des Testfalls ist hoch, wenn die Netze *fehlen*, **und** das Bild valide ist.
   - Führen Sie Selektion, Crossover und Mutation für **beide** Populationen getrennt durch.

### Visualisierung des „Arms Race"

Stellen Sie über die Generationen dar, wie sich Genauigkeit der Klassifikatoren und Schwierigkeit der Testfälle entwickeln.

### Analyse

Analysieren Sie, ob und wie die Populationen mit der Zeit „mitwachsen" (Koevolution) — und ob sich schließlich stabile oder extrem spezialisierte Lösungen herausbilden.

:::quiz{src="05-05-aufgabenblatt-6.quiz.json"}
:::