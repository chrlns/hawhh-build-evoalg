## Piccola modifica, grande effetto

Adattamenti minimi dei parametri **possono avere un grande effetto** sui risultati!

Importante con buoni risultati:

- **Noti tutti i parametri**, per poco importanti che possano sembrare.
- **Noti il random seed**, così che il risultato possa essere riprodotto.

## Grande modifica, piccola efficacia

A volte modifica in modo consistente qualcosa nell'algoritmo o nei parametri:

- Se il risultato diventa migliore: fantastico!
- Se il risultato **rimane invariato**: questo è un **indizio di un problema fondamentale**:
  - L'EA è forse inadatto alla risoluzione del problema.
  - Il problema non è ancora stato formulato abbastanza bene (in particolare la **funzione di fitness**).
- Rimedio: **test sistematico dei parametri**.