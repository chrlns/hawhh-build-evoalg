## Ein Durchlauf genügt nicht!

Vergleicht man zwei Algorithmen anhand einzelner Läufe (zum Beispiel der Kosten des besten Individuums pro Generation), so ist die Aussage **nicht korrekt** — wegen der stochastischen Natur der EAs ist jeder Durchlauf anders.

**Monte-Carlo-Simulation**: Das Experiment wird *n*-mal mit **neuen Zufallszahlen** wiederholt. Erst dann lassen sich Algorithmen sinnvoll vergleichen.

## Vergleichsmetriken

Aus den *n* Wiederholungen lassen sich unter anderem bestimmen:

- **Arithmetisches Mittel**
- **Varianz**
- **Best Case**
- **Worst Case**

## Erfolgsrate (Success Rate)

Die Erfolgsrate misst den Prozentsatz erfolgreicher Simulationen, bei denen ein Wert unterhalb eines **Schwellenwerts** gefunden wird.

- Die (beliebige) Wahl des Schwellenwerts und der Anzahl der Durchläufe **beeinflusst** die Erfolgsrate.
- Eine unrealistisch große Anzahl von Durchläufen ist erforderlich, um eine verlässliche Schätzung zu erhalten.
- Die Erfolgsrate allein liefert **keine ausreichende Aussagekraft** und sollte mit anderen Metriken ergänzt werden.

## Zufallszahlen

- Das Verständnis von Zufallsgeneratoren ist entscheidend für valide EA-Simulationsergebnisse.
- Der Zufallsgenerator beeinflusst die Leistung des EAs. Aber: Die Qualität des Zufallsgenerators **korreliert nicht zwangsläufig** mit der Qualität der EA-Lösung — das ist abhängig von Problem und Algorithmus.
- Die meisten Zufallszahlen sind **pseudozufällig** und werden mit deterministischen Algorithmen erzeugt. (Sind EAs dann wirklich stochastische Algorithmen?)
