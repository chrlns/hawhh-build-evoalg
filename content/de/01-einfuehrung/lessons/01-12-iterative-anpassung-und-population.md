Wie am [Bergsteigeralgorithmus](01-07-bergsteiger-metapher.html) zu sehen war, läuft die Suche nach dem Ziel in kleinen, unabhängigen Schritten. Nach jedem Schritt wird ggf. geprüft, ob wir uns noch auf dem richtigen Weg befinden, und eventuell die Richtung angepasst. Dieses schrittweise Vorgehen nennen wir **iterativ**.

Dieses Prinzip finden wir auch in der Biologie: Es entsteht nicht plötzlich das perfekte Lebewesen, sondern mit kleinen Anpassungen in jeder neuen Generation (also dem Iterationsschritt) gelingt eine Anpassung an die sich ändernde Umwelt.

:::note{title="Aktuelles Beispiel"}
Da wir Menschen den Planeten durch unsere industriellen Einflüsse so stark verändern, kann es in einigen Ökosystemen passieren, dass es den Lebewesen nicht mehr gelingt, durch kleinere Anpassungen an die disruptiven Änderungen anzupassen. Die Folge: Einzelne Arten und damit ganze Ökosysteme sterben aus.
:::

Wie in der Natur Populationen von Lebewesen wetteifern, setzen auch EA mehrere Lösungskandidaten gleichzeitig ein. Wir verwenden in aller Regel eine Menge von Lösungskandidaten (genannt **Population**), die über die Iterationen des Algorithmus hin optimieren.
