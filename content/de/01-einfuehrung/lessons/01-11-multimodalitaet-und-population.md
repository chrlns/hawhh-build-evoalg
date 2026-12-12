:::note{title="Unimodal? — Die Praxis ist multimodal"}
Sehr einfache Funktionen mit nur einem Extremum (unimodal) kommen in der Praxis selten vor. Meist wollen wir **multimodale** Funktionen untersuchen, die mehrere Extremstellen besitzen. Hier stößt Hill Climbing an seine Grenzen: Prinzipbedingt wählt es wegen der lokalen Suchstrategie das nächstgelegene Minimum.
:::

Abbildung: Die Fletcher-Powell-Funktion ist ein Beispiel für eine multimodale Testfunktion mit vielen lokalen Minima.

![Fletcher-Powell-Funktion, dreidimensionale Darstellung mit vielen lokalen Minima](../assets/media/fletcher_powell.png)

Zurück zum Bergsteiger-Bild: Nehmen wir an, der Bergsteiger ist nicht allein unterwegs, sondern in einer größeren Gruppe. Idealerweise springen alle per Fallschirm gleichmäßig über das komplette Gebirge verteilt ab. Führt dann jeder für sich den Bergsteigeralgorithmus durch, landen sie (sofern es mehrere Berge gibt) auf unterschiedlichen Gipfeln. Am Ende vergleichen sie nur ihre Höhenmesserwerte.

Übertragen auf Algorithmen: Wir starten nicht mit einem (zufälligen) Ausgangspunkt, sondern mit mehreren, möglichst gleichverteilt über den kompletten Suchraum verteilten Startpunkten. Diese Punkte im Suchraum nennt man in Anlehnung an die Biologie **Individuen** (oder mathematischer: *Lösungskandidaten*), ihre Menge **Population**. EA verknüpfen das Grundprinzip der iterativen Lösungsanpassung mit der Idee der Population — dazu gleich mehr in den [Grundprinzipien](01-12-iterative-anpassung-und-population.html).
