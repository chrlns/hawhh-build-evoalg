Einen wesentlichen Einfluss auf die Performanz eines GA hat die Auswertung der Fitnessfunktion — sie ist der anwendungsspezifische Teil des Algorithmus. Die Funktion bewertet die Tauglichkeit eines Lösungskandidaten und liefert einen Fitnesswert zurück:

- Ist das Problem als **Minimierungsproblem** formuliert, spricht man von **Kostenfunktion**.
- Bei **Maximierung** spricht man von **Fitnessfunktion**.

Beides sind *Zielfunktionen* (engl. *objective function*):

```text
min_x f(x)  ⇒  f ist Kostenfunktion oder Zielfunktion
max_x f(x)  ⇒  f ist Fitnessfunktion oder Zielfunktion
```
