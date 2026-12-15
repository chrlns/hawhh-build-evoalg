In der Grundform des Algorithmus wird die Menge der neuen Kinder zur Population der nächsten Generation — in dieser Form „überlebt" keine Lösung der Elterngeneration. In EA existiert das Konzept des **Elitismus** (engl. *elitism*): Der Teil der Elterngeneration mit der höchsten Fitness wird **ohne Änderung** in die neue Generation übernommen (entsprechend weniger Kinder werden erzeugt). Damit wird sichergestellt, dass bereits sehr gute Lösungen nicht verloren gehen.

:::figure{src="elitismus.svg" alt="Elitismus: Das fitteste Individuum der Elterngeneration geht unverändert in die nächste Generation über"}
:::

:::note{title="Warum Elitismus notwendig ist"}
Elitismus ist zwingend notwendig, damit der GA sicher zu einer Lösung konvergiert — andernfalls verhält er sich eher wie ein „Random Walk".
:::

Die hier beschriebenen GAs verwenden eine **direkte Kodierung**: Das kodierte „Genom" ist auch die eigentliche Lösung. In der Natur werden Gene (Genotyp) von der RNA in Proteine (Phänotyp) umgesetzt. Auch in GAs ist dieses Prinzip bekannt — z. B. beim Evolvieren von KNN, wie später am Beispiel des [NEAT-Algorithmus](04-05-neat-grundlagen.html) gezeigt wird.
