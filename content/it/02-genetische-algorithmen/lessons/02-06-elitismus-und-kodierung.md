Nella forma base dell'algoritmo, l'insieme dei nuovi figli passa alla popolazione della generazione successiva — in questa forma "sopravvive" nessuna soluzione della generazione genitoriale. Negli EA esiste il concetto di **elitismo** (in inglese *elitism*): la parte della generazione genitoriale con la fitness più elevata viene adottata nella nuova generazione **senza modifiche** (di conseguenza vengono generati meno figli). Così si garantisce che soluzioni già molto buone non vadano perdute.

:::figure{src="elitismus.svg" alt="Elitismo: l'individuo più adatto della generazione parentale passa alla generazione successiva senza modifiche"}
:::

:::note{title="Perché l'elitismo è necessario"}
L'elitismo è assolutamente necessario affinché il GA converga in modo sicuro a una soluzione — altrimenti si comporta piuttosto come un "Random Walk".
:::

I GA descritti qui utilizzano una **codifica diretta**: il "genoma" codificato è anche la soluzione vera e propria. In natura i geni (genotipo) vengono tradotti dalla RNA in proteine (fenotipo). Anche nei GA questo principio è noto — per esempio nell'evoluzione di KNN, come sarà mostrato più avanti nell'esempio dell'[algoritmo NEAT](04-05-neat-grundlagen.html).
