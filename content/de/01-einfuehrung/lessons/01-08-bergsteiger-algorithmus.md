:::figure{src="hillclimbing-lokale-optima.svg" alt="Fitnesstlandschaft mit mehreren lokalen und einem globalen Optimum: Hill Climbing bleibt im lokalen Optimum stecken"}
:::

```text
SOLANGE Gipfel nicht erreicht
    WÄHLE Richtung mit höchster Steigung
    GEHE Schritt in gewählte Richtung
ENDE SOLANGE
```

Dieser Algorithmus kommt zu einem Ende, unter der Bedingung dass es tatsächlich einen Gipfel gibt: In jedem Schritt wählen wir die Richtung aus, die uns näher an den Gipfel bringt. Auf einer unendlichen Ebene ohne Erhebung würde der Ansatz allerdings nicht funktionieren.

Die Beschreibung ist jedoch ungenau: Woher wissen wir, wann wir am Gipfel angelangt sind? Und wie wählen wir die Richtung mit der höchsten Steigung? In jede mögliche Richtung zu drehen und die Steigung zu prüfen, wäre aufwändig und langsam.

Eine Alternative: Sobald wir eine Richtung mit beliebiger positiver Steigung gefunden haben, laufen wir einfach weiter und wählen erst eine neue Richtung, wenn es in der aktuellen Richtung nicht mehr bergauf geht. Anstelle der erschöpfenden Suche genügt es, wenn die neue Richtung *grob* besser ist — wir akzeptieren sie auch, wenn sie nicht optimal ist. Das nennt man **Heuristik**. Eine neue Richtung können wir zufällig wählen (*Randomisierung*) oder aus der aktuellen Richtung ableiten.

```text
SOLANGE eine Richtung d mit positiver Steigung vorhanden
    GEHE n Schritte in gewählte Richtung
    WÄHLE heuristisch neue Richtung d_h mit Steigung(d_h) > Steigung(d)
    d := d_h
ENDE SOLANGE
```
