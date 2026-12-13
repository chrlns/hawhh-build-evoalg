Bisher ging man davon aus, dass die Fitnessfunktion eindeutig definiert ist. **Das muss nicht so sein!** Approximative Bewertungen treten auf oder werden nötig, wenn:

- die Fitnessfunktion **rauscht**,
- Lösungen **zeitabhängig oder instabil** sind,
- die **Berechnung zu aufwändig** ist.

## Rauschende Fitnessfunktion

Beispiel Motorenprüfstand: Der Verbrauch wird über das Kraftstoffgewicht vor/nach dem Test ermittelt; die Abgasanalyse (CO, CO₂) ist aufwendiger. Häufig bei der Verarbeitung von **Messwerten** — jeder Sensor rauscht mehr oder weniger (Zufallsprozesse).

Grundsätzliche Frage: Ist das Individuum wirklich so gut/schlecht, oder nur durch zufällige Einflüsse?

**Abhilfe**: Das Individuum wird zu unterschiedlichen Zeitpunkten **mehfach bewertet und der Fitnesswert gemittelt**.

## Stabile Lösungen

Manchmal ist eine suboptimale, aber **stabilere** Lösung vorzuziehen (Beispiel Auto-Routing: die etwas längere Route statt der kürzeren, staugefährdeten Strecke). Im Algorithmus lässt sich mit künstlichem Rauschen auf stabile Lösungen testen.

## Zeitaufwändige Bewertungen

Die Fitnessfunktion ist kritisch für die Performanz eines EA — besonders wenn sie extrem aufwändig ist oder auf einer realen Anwendung basiert. Was tun?

- EA nutzen, die **möglichst wenig Fitnessbewertungen** benötigen (z. B. Evolutionäre Strategien).
- Einen **Cache** für bereits bewertete Individuen nutzen.
- Ein **Modell** nutzen, das die tatsächliche Fitnessfunktion annähert (modell-basierte Fitnessbewertung: M(x) ≈ F(x), mit regelmäßigem Modell-Update durch echte Bewertungen).
