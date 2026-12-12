Als erste Hinführung zu den evolutionären Algorithmen dient oft der **Bergsteigeralgorithmus** (*hill climbing algorithm*). Hill Climbing ist eine Familie einfacher und doch oft effektiver Optimierungsalgorithmen.

## Die Metapher: Bergsteigen im Nebel

Angenommen, wir wollen den höchsten Punkt in einer Landschaft, z. B. einem Gebirge, erklimmen, in der wir vor lauter Nebel nicht alles überblicken können. Eine erste Strategie: einen Schritt in die Richtung mit der höchsten Steigung gehen. Nach dem (oder mehreren) Schritten prüfen wir, ob wir immer noch in die Richtung mit höchster Steigung gehen. Wir betrachten nur das, was sich direkt unter unseren Füßen befindet — wir verfolgen eine **lokale Suchstrategie**.

Wenn kein Nebel herrschen würde, wäre es vermutlich klüger, sich ausgiebig umzuschauen und unseren Weg in Richtung der mutmaßlich höchsten Erhebung fortzusetzen. Eine solche **globale Suchstrategie** ist häufig praktisch nicht durchführbar — in unserem Beispiel laufen wir durch Nebel und haben keine Sicht auf die Gipfel.

## Erster Versuch

```text
WÄHRE Gipfel nicht erreicht
    WÄHLE Richtung mit höchster Steigung
    GEHE Schritt in gewählte Richtung
ENDE WÄHRE
```

Dieser Algorithmus kommt zu einem Ende, unter der Bedingung dass es tatsächlich einen Gipfel gibt: In jedem Schritt wählen wir die Richtung aus, die uns näher an den Gipfel bringt. Auf einer unendlichen Ebene ohne Erhebung würde der Ansatz allerdings nicht funktionieren.

Die Beschreibung ist jedoch ungenau: Woher wissen wir, wann wir am Gipfel angelangt sind? Und wie wählen wir die Richtung mit der höchsten Steigung? In jede mögliche Richtung zu drehen und die Steigung zu prüfen, wäre aufwändig und langsam.

## Heuristik und Randomisierung

Eine Alternative: Sobald wir eine Richtung mit beliebiger positiver Steigung gefunden haben, laufen wir einfach weiter und wählen erst eine neue Richtung, wenn es in der aktuellen Richtung nicht mehr bergauf geht. Anstelle der erschöpfenden Suche genügt es, wenn die neue Richtung *grob* besser ist — wir akzeptieren sie auch, wenn sie nicht optimal ist. Das nennt man **Heuristik**. Eine neue Richtung können wir zufällig wählen (*Randomisierung*) oder aus der aktuellen Richtung ableiten.

```text
WÄHRE eine Richtung d mit positiver Steigung vorhanden
    GEHE n Schritte in gewählte Richtung
    WÄHLE heuristisch neue Richtung d_h mit Steigung(d_h) > Steigung(d)
    d := d_h
ENDE WÄHRE
```

## Formulierung für Optimierungsprobleme

Verabschieden wir uns vom Bergsteiger-Bild und formulieren den Algorithmus allgemein. Sei `f` eine **unimodale** Funktion mit `f: ℝⁿ → ℝ`, für die ein `x` gesucht wird, sodass `f(x)` minimal wird. Wir formulieren das Problem als Minimierungsproblem: min<sub>x</sub> `f(x)` — anschaulich suchen wir nicht den Gipfel, sondern das tiefste Tal.

Die Variante *steepest descent hill climbing* geht in jeder Dimension einen kleinen zufälligen Schritt im Bereich ±ε und wählt die Richtung des steilsten Abstiegs:

```text
x₀ := x ∈ ℝⁿ
ε    := kleine Schrittweite
WÄHRE Abbruchbedingung nicht erreicht
    FÜR q in [1, n]           // kleiner Schritt in jede Richtung
        ξ ~ U(−ε, ε)          // zufällige kleine Schrittgröße
        x_q := x₀
        x_q[q] := x_q[q] + ξ
    ENDE FÜR
    x* := ARGMIN über alle x_q von f(x_q)   // steilster Abstieg
    WENN f(x*) < f(x₀)
        x₀ := x*               // Abstiegsrichtung gefunden
    SONST
        Abbruch: (lokales) Minimum erreicht
        x₀ könnte zufällig neu gesetzt werden, um andernorts fortzufahren
    ENDE WENN
ENDE WÄHRE
```

Die Heuristik steckt in der Wahl der **Schrittweite** ε: Sehr kleine Schritte erreichen das Minimum genauer, brauchen aber viele Iterationen. Zu große Schritte springen vielleicht über das Ziel hinaus, kommen aber schneller in die Nähe des Minimums. Zahlreiche Verbesserungen sind möglich, z. B. eine dynamische Anpassung der Schrittweite oder das zufällige Auswählen einzelner Dimensionen.

:::note{title="Unimodal? — Die Praxis ist multimodal"}
Sehr einfache Funktionen mit nur einem Extremum (unimodal) kommen in der Praxis selten vor. Meist wollen wir **multimodale** Funktionen untersuchen, die mehrere Extremstellen besitzen. Hier stößt Hill Climbing an seine Grenzen: Prinzipbedingt wählt es wegen der lokalen Suchstrategie das nächstgelegene Minimum.
:::

Abbildung: Die Fletcher-Powell-Funktion ist ein Beispiel für eine multimodale Testfunktion mit vielen lokalen Minima.

![Fletcher-Powell-Funktion, dreidimensionale Darstellung mit vielen lokalen Minima](../assets/media/fletcher_powell.png)

## Von einem Startpunkt zur Population

Zurück zum Bergsteiger-Bild: Nehmen wir an, der Bergsteiger ist nicht allein unterwegs, sondern in einer größeren Gruppe. Idealerweise springen alle per Fallschirm gleichmäßig über das komplette Gebirge verteilt ab. Führt dann jeder für sich den Bergsteigeralgorithmus durch, landen sie (sofern es mehrere Berge gibt) auf unterschiedlichen Gipfeln. Am Ende vergleichen sie nur ihre Höhenmesserwerte.

Übertragen auf Algorithmen: Wir starten nicht mit einem (zufälligen) Ausgangspunkt, sondern mit mehreren, möglichst gleichverteilt über den kompletten Suchraum verteilten Startpunkten. Diese Punkte im Suchraum nennt man in Anlehnung an die Biologie **Individuen** (oder mathematischer: *Lösungskandidaten*), ihre Menge **Population**. EA verknüpfen das Grundprinzip der iterativen Lösungsanpassung mit der Idee der Population — dazu gleich mehr in den [Grundprinzipien](01-04-grundprinzipien.html).

## Interaktiv: Hill Climbing auf f(x) = x²

Das folgende Beispiel minimiert die einfache Funktion `f(x) = x²` in JavaScript direkt im Browser. Bearbeiten Sie den Code (z. B. die Schrittweite oder die Startposition) und führen Sie ihn aus:

:::runnable{lang="js"}
// Hill Climbing (Steepest Descent) auf f(x) = x^2
function f(x) { return x * x; }

let x = 4.0;                 // Startposition
const epsilon = 0.5;         // Schrittweite (Heuristik)

for (let i = 0; i < 50; i++) {
  const links = x - epsilon;
  const rechts = x + epsilon;
  if (f(links) < f(x) && f(links) <= f(rechts)) {
    x = links;
  } else if (f(rechts) < f(x)) {
    x = rechts;
  } else {
    console.log("Generation " + i + ": lokales Minimum bei x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
    break;
  }
  if (i % 10 === 0) console.log("Schritt " + i + ": x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
}
console.log("Ergebnis: x = " + x.toFixed(6) + " mit f(x) = " + f(x).toFixed(6));
:::

:::quiz{src="01-03-bergsteigeralgorithmus.quiz.json"}
:::