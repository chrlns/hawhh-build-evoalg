## Bewertung durch Testfälle

Für viele Probleme kann überhaupt keine allgemein gültige Bewertungsfunktion bestimmt werden.

Beispiel: Für eine Stadt sollen die Intervalle der Ampelschaltungen so eingestellt werden, dass in allen Verkehrssituationen die Wartezeiten gering sind. Es stehen Daten aus verschiedenen Verkehrssituationen zur Verfügung, auf deren Basis mehrere Zyklen simuliert werden.

- Intuitiver Ansatz: Wir beschränken uns auf **Testfälle**.
- Problem: EA optimiert auf die Testfälle → **keine Generalisierung!**

## Koevolutionärer Algorithmus

- Population P^(L) von **Lösungskandidaten** und Population P^(T) von **Testfällen**.
- Bei jedem Test wird ein Individuum in Bezug auf einen Testfall bewertet.
- Sei x ∈ [0, 1] die Bewertung eines Individuums bezüglich eines Tests — dann ist **1 − x die Bewertung des Tests**.
- Die letzten v Bewertungen werden im Individuum und Testfall gespeichert → **Mittelwertbildung**.
- Fitnessbasierte Selektion von Individuum und Test.

So entstehen gegenseitiger Druck und Adaptation auf beiden Seiten — ein typisches Muster in praktischen Evolutionsprozessen.
