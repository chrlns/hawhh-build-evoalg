I **vincoli** (in inglese *constraints*) limitano ulteriormente l'area delle possibili soluzioni. Essi sono un criterio aggiuntivo accanto alla funzione di valutazione `f`, con cui i candidati soluzione vengono giudicati.

Per uno spazio di ricerca Ω dato, un vincolo è almeno una funzione della forma:

```text
rand: Ω → {true, false}
```

Perché "almeno"? Perché può esserci anche funzioni di vincolo che indicano *quanto fortemente* il vincolo è stato violato.

## Vincoli rigidi e vincoli morbidi

- **Vincolo rigido**: deve assolutamente essere soddisfatto → gli individui che non lo soddisfano sono spesso **non validi**.
- **Vincolo morbido**: dovrebbe essere soddisfatto → gli individui che non lo soddisfano sono comunque **validi**.

## Esempio: impianto industriale

Un piano di occupazione per macchine deve essere ottimizzato — quale produce quale macchina quando?

- *Vincolo rigido*: l'ordine deve essere rispettato, per esempio prima forare i fori per le viti e solo poi montare le viti.
- *Vincolo morbido*: il tempo inattivo di ogni macchina dovrebbe stare sotto i 10 minuti.