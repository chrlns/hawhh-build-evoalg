### 1. Minimale Topologie (Komplexifizierung)

NEAT initialisiert die Population zunächst mit der kleinstmöglichen Komplexität: Die KNN haben zu Beginn nur eine Eingabe- und eine Ausgabeschicht, deren Neuronenanzahl durch den Anwendungsfall vorgegeben ist. Der Algorithmus **fügt in seinem Mutationsschritt neue Neuronen und Verbindungen hinzu**, sodass mit jeder Generation komplexere und unterschiedliche Individuen entstehen. Dieses Prinzip wird **Komplexifizierung** (engl. *complexification*) genannt.

### 2. Verfolgung von Topologieänderungen (Innovation Numbers)

Wenn unterschiedliche Topologien — also unterschiedliche Anzahl von Verbindungen und Neuronen — evolviert werden, stellt sich die Frage, wie zusammengehörige Genabschnitte in einem eindimensionalen Vektor kombiniert werden können. NEAT löst das Problem mit einer globalen **Innovation Number**, die jedem neu hinzugefügten Gen zugewiesen wird. Die Nummer wird auch **vererbt**, sodass in den Nachkommen übereinstimmende Gene für die Verschmelzung (Crossover) gefunden werden können. Die Anzahl übereinstimmender Gene bestimmt außerdem die Ähnlichkeit zwischen Individuen.

### 3. Spezies

Wenn KNN in NEAT mutieren und sich ihre Komplexität erhöht, ist es wahrscheinlich, dass die Fitness **zunächst abnimmt**, bevor die Gewichte auf die neue Topologie trainiert sind. Damit mutierte Individuen nicht wegen ihrer anfänglichen Schwäche von einfacheren Konkurrenten verdrängt werden, führt NEAT das Konzept der **Spezies** ein:

- Ähneln sich Individuen stark (sehr ähnliches Genom), werden sie zu einer Spezies zusammengefasst.
- Vererbung und Selektion finden nur **innerhalb einer Spezies** statt.
- So ist sichergestellt, dass topologisch unterschiedliche Individuen einander nicht verdrängen, sondern nur schwächere Exemplare der eigenen Spezies.

Mit diesem Konzept ist in NEAT **Koevolution** möglich: die parallele Optimierung unterschiedlicher Lösungsansätze über viele Generationen.
