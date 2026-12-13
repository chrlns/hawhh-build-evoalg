Um einen FSM visuell darzustellen, verwendet man häufig ein **Zustandsdiagramm**: Jeder Zustand wird durch einen Kreis dargestellt, Übergänge durch Pfeile. Der Startzustand wird durch einen Pfeil mit einem leeren Kreis gekennzeichnet, Endzustände durch doppelte Kreise.

Beispiel: Ein Automat mit den Zuständen q₁ (Start), q₂ und q₃ (Endzustand) über dem Alphabet {0, 1}:

- In q₁: Bei Eingabe `0` bleibt der Automat in q₁ (Selbstschleife); bei `1` geht er nach q₂.
- In q₂: Bei `1` bleibt er in q₂; bei `0` geht er nach q₃.
- In q₃: Bei `0` oder `1` geht er zurück nach q₂.

Die Eingabesequenz `101` führt dabei von q₁ über q₂ → q₃ → q₂ und wird von diesem Automaten **nicht** akzeptiert (q₂ ist kein Endzustand), die Sequenz `10` endet dagegen in q₃ und wird akzeptiert.
