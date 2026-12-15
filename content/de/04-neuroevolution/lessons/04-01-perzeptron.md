Künstliche neuronale Netze (KNN) sind den biologischen neuronalen Netzen nachempfunden, wie man sie im Gehirn von Wirbeltieren findet. KNN — wie auch ihre biologischen Vorbilder — bestehen aus **Neuronen**, die über **Synapsen** miteinander verbunden sind.

Zu einer ersten einfachen Modellierung eines Neurons gehört das Ende der 1950er-Jahre von Frank Rosenblatt vorgestellte **Perzeptron**. Das Perzeptron besitzt *n* Eingänge; jede eingehende Verbindung ist mit einem reellen Gewicht `w_i` gewichtet.

Ein Perzeptron berechnet die mit `w` gewichtete Summe `z` seiner *n* Eingaben `x`:

```text
z = Σ (i=1..n) w_i · x_i  =  wᵀ · x
```

Die Ausgabe `h` des Perzeptrons ist das Ergebnis der Anwendung der **Aktivierungsfunktion** `f` auf die gewichtete Summe:

```text
h = f(z)
```

:::figure{src="perzeptron.svg" alt="Perzeptron: gewichtete Summe der Eingänge, weitergeleitet durch die Aktivierungsfunktion f"}
:::
