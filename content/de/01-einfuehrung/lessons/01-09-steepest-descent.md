Verabschieden wir uns vom Bergsteiger-Bild und formulieren den Algorithmus allgemein. Sei `f` eine **unimodale** Funktion mit `f: ℝⁿ → ℝ`, für die ein `x` gesucht wird, sodass `f(x)` minimal wird. Wir formulieren das Problem als Minimierungsproblem: min<sub>x</sub> `f(x)` — anschaulich suchen wir nicht den Gipfel, sondern das tiefste Tal.

Die Variante *steepest descent hill climbing* geht in jeder Dimension einen kleinen zufälligen Schritt im Bereich ±ε und wählt die Richtung des steilsten Abstiegs:

```text
x₀ := x ∈ ℝⁿ
ε    := kleine Schrittweite
SOLANGE Abbruchbedingung nicht erreicht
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
ENDE SOLANGE
```

Die Heuristik steckt in der Wahl der **Schrittweite** ε: Sehr kleine Schritte erreichen das Minimum genauer, brauchen aber viele Iterationen. Zu große Schritte springen vielleicht über das Ziel hinaus, kommen aber schneller in die Nähe des Minimums. Zahlreiche Verbesserungen sind möglich, z. B. eine dynamische Anpassung der Schrittweite oder das zufällige Auswählen einzelner Dimensionen.
