La natura genera (non volontariamente) durante la copia del codice genetico occasionalmente errori: il DNA non viene copiato perfettamente, la copia contiene talvolta errori minori — le cosiddette **mutazioni**. Le mutazioni possono influire sull'organismo vivente, sia positivamente che negativamente:

- Le mutazioni negative si sviluppano in modo svantaggioso rispetto alle varianti non mutate (per esempio nella capacità riproduttiva o nella capacità di mimetizzazione).
- Le mutazioni positive creano un vantaggio di sopravvivenza e si diffondono. Così i batteri, per esempio, riescono relativamente rapidamente ad adattarsi agli antibiotici: solo i batteri con mutazione vantaggiosa sopravvivono al trattamento e sono resistenti.

In natura avviene mediante la sopravvivenza una **selezione implicita**; questa selezione forma la base per la generazione successiva.

Gli EA usano la mutazione come passo importante per introdurre **variazione** nella popolazione: piccole modifiche casuali alle singole dimensioni di una possibile soluzione portano l'euristica anche negli EA. La selezione negli EA avviene invece **esplicitamente**: mediante la valutazione degli individui tramite la funzione obiettivo, l'EA può decidere quali candidati soluzione scartare e quali adottare nella generazione successiva. La sopravvivenza dei migliori candidati non è però un obbligo — gli EA possono raggiungere l'obiettivo anche solo con ricombinazione e trasmissione ereditaria.

In natura agli organismi viventi di successo riescono ad accoppiarsi (nella riproduzione sessuata) oppure a sopravvivere finché possono produrre discendenti (per esempio i batteri). Così il codice genetico dei genitori viene mantenuto oppure **combinato**, per generare un genoma adattato per la discendenza.

Questo principio lo usano anche gli EA. L'idea: individui che sono già piuttosto vicini alla soluzione cercata (in base al risultato della funzione di fitness) si possono **combinare**, per arrivare ancora più vicino all'ottimo.