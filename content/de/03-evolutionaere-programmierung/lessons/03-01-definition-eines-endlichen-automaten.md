Endliche Automaten sind abstrakte mathematische Modelle, die eine zentrale Rolle insbesondere in der theoretischen Informatik spielen. Sie sind ein grundlegendes Konzept zur Modellierung von Prozessen, Algorithmen und Informationsverarbeitung — und bilden in der evolutionären Programmierung häufig die Kodierung der zu evolvierenden Individuen.

Ein endlicher Automat (engl. *finite state machine*, FSM) ist eine formale Struktur, die durch ein 5-Tupel repräsentiert wird:

```text
M = (Q, Σ, δ, q₀, F)
```

wobei:

- `Q` eine endliche Menge von **Zuständen** ist.
- `Σ` eine endliche Menge von **Eingabesymbolen** ist (das Eingabealphabet).
- `δ: Q × Σ → Q` die **Übergangsfunktion** ist, die den Übergang von einem Zustand in einen anderen basierend auf einem Eingabesymbol beschreibt.
- `q₀` der **Startzustand** ist, mit `q₀ ∈ Q`.
- `F` die Menge der **Endzustände** ist, mit `F ⊆ Q`.

Ein FSM verarbeitet eine Eingabesequenz Symbol für Symbol, indem er seinen Zustand gemäß der Übergangsfunktion aktualisiert. Der Automat **akzeptiert** die Eingabe, wenn er nach der Verarbeitung in einem Endzustand landet.
