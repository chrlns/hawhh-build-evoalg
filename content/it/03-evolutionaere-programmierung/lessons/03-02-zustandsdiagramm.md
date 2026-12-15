Per rappresentare visivamente un FSM si usa spesso un **diagramma di stati**: ogni stato è rappresentato da un cerchio, le transizioni da frecce. Lo stato iniziale è contrassegnato da una freccia con un cerchio vuoto, gli stati finali da cerchi doppi.

Esempio: un automa con gli stati q₁ (iniziale), q₂ e q₃ (stato finale) sull'alfabeto {0, 1}:

- In q₁: con l'ingresso `0` l'automa resta in q₁ (autoanello); con `1` va in q₂.
- In q₂: con `1` resta in q₂; con `0` va in q₃.
- In q₃: con `0` oppure `1` torna indietro in q₂.

La sequenza in ingresso `101` porta così da q₁ via q₂ → q₃ → q₂ e da questo automa **non** viene accettata (q₂ non è uno stato finale), mentre la sequenza `10` termina in q₃ e viene accettata.