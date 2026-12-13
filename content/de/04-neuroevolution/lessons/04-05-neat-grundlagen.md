Evolutionäre Algorithmen wurden bereits früh genutzt, um die **Verbindungsgewichte** von KNN mit fester Struktur zu optimieren — beispielsweise mit Differential Evolution. Doch auch die **Struktur** (Topologie) eines KNN hat Einfluss auf die Leistungsfähigkeit und Trainierbarkeit des Netzes, selbst wenn im Grundsatz ein voll konnektiertes KNN mit nur einem Hidden Layer jede kontinuierliche Funktion annähern kann.

Eine algorithmische Anpassung der Topologie ist auch deshalb notwendig, weil die manuelle Anpassung nur über Versuch und Irrtum funktioniert und damit beträchtlichen menschlichen Aufwand bedeutet. Die Klasse der Algorithmen bzw. KNN, bei denen sowohl **Topologie als auch Gewichte** evolviert werden, nennt man *Topology and Weight Evolving Artificial Neural Networks* (**TWEANNs**).

Der **NEAT**-Algorithmus (*Neuroevolution of Augmenting Topologies*, Stanley & Miikkulainen, 2002) gehört in diese Klasse und verwendet **direkte Kodierung**, um die Knoten und Verbindungen des KNN im Genom darzustellen. NEAT nutzt dafür **zwei separate Genome** für Neuronen und Verbindungen.

NEAT besitzt drei wesentliche Eigenheiten:
