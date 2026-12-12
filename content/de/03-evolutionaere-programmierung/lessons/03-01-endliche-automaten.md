Endliche Automaten sind abstrakte mathematische Modelle, die eine zentrale Rolle insbesondere in der theoretischen Informatik spielen. Sie sind ein grundlegendes Konzept zur Modellierung von Prozessen, Algorithmen und Informationsverarbeitung — und bilden in der evolutionären Programmierung häufig die Kodierung der zu evolvierenden Individuen.

## Definition eines endlichen Automaten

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

## Zustandsdiagramm

Um einen FSM visuell darzustellen, verwendet man häufig ein **Zustandsdiagramm**: Jeder Zustand wird durch einen Kreis dargestellt, Übergänge durch Pfeile. Der Startzustand wird durch einen Pfeil mit einem leeren Kreis gekennzeichnet, Endzustände durch doppelte Kreise.

Beispiel: Ein Automat mit den Zuständen q₁ (Start), q₂ und q₃ (Endzustand) über dem Alphabet {0, 1}:

- In q₁: Bei Eingabe `0` bleibt der Automat in q₁ (Selbstschleife); bei `1` geht er nach q₂.
- In q₂: Bei `1` bleibt er in q₂; bei `0` geht er nach q₃.
- In q₃: Bei `0` oder `1` geht er zurück nach q₂.

Die Eingabesequenz `101` führt dabei von q₁ über q₂ → q₃ → q₂ und wird von diesem Automaten **nicht** akzeptiert (q₂ ist kein Endzustand), die Sequenz `10` endet dagegen in q₃ und wird akzeptiert.

## Arten endlicher Automaten

Es gibt verschiedene Arten von FSM, darunter:

- **Deterministische endliche Automaten (DEA)**: Zu jedem Zustand und jedem Eingabesymbol gibt es genau einen Folgezustand; die Verarbeitung einer Eingabe ist eindeutig.
- **Nichtdeterministische endliche Automaten (NEA)**: Ein Zustand kann für dasselbe Eingabesymbol mehrere Übergänge haben.

## Anwendung in der evolutionären Programmierung

:::note{title="Arbeitsstand des Skripts"}
Der Abschnitt „Anwendungen in der Evolutionären Programmierung" ist im Vorlagenskript derzeit noch offen (Platzhalter). Diese Lektion behandelt daher die Grundlagen endlicher Automaten; die konkrete Rolle der FSMs als Genom-Kodierung in EA folgt, sobald die Quelle vorliegt.
:::

:::quiz{src="03-01-endliche-automaten.quiz.json"}
:::