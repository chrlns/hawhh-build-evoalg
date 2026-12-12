**Lernziele**

- Mehrziel-Optimierungsprobleme (Multi-Objective Problems, MOPs) kennenlernen.
- Mit der Python-Bibliothek Pymoo Mehrziel-Optimierung mit evolutionären Algorithmen durchführen.
- Pareto-Fronten plotten und mit bekannten Lösungen vergleichen.

## Die Testprobleme

### Schaffers Problem

Schaffers Problem besteht aus **zwei zu minimierenden Zielfunktionen** mit einer Variablen `x ∈ [−10, 10]`:

```text
min f₁(x) = x²
min f₂(x) = (x − 2)²
```

Die beiden Ziele kontrahieren: Kleineres x verbessert f₁, verschlechtert aber f₂.

### Tanakas Problem

Tanakas Problem ist etwas komplizierter: zwei Zielfunktionen mit **Randbedingungen**, die minimiert werden sollen:

```text
min f₁(x₁, x₂) = x₁
min f₂(x₁, x₂) = x₂
```

mit den Randbedingungen `C₁` und `C₂` und `x₁, x₂ ∈ [0, π]`:

```text
C₁(x₁, x₂):  x₁² + x₂² − 1 − 0.1 · cos(16 · arctan(x₁/x₂)) ≥ 0
C₂(x₁, x₂):  (x₁ − 0.5)² + (x₂ − 0.5)² ≤ 0.5
```

## Aufgaben

### 1. Bibliothek

Es ist aufwändig und fehlerträchtig, einen EA für die Mehrzieloptimierung selbst zu implementieren — auch wenn das das Verständnis fördert. Empfohlen wird die Python-Bibliothek **Pymoo** (pymoo.org). Tanakas Problem ist bereits in Pymoo integriert, Schaffers Problem können Sie selbst hinzufügen.

### 2. Plotten der Funktionen

Stellen Sie beide Funktionen in separaten Plots grafisch dar und beziehen Sie die Nebenbedingungen mit ein. Pymoo bietet dafür entsprechende Funktionen.

### 3. Optimierung und Vergleich der Algorithmen

Nutzen Sie eine Auswahl der in Pymoo integrierten EA-basierten Algorithmen, um Lösungen für die Testprobleme zu finden. Verwenden Sie nicht nur die Standard-Algorithmen GA und DE, sondern auch **spezielle Algorithmen für die Mehrzieloptimierung**. Experimentieren Sie gerne mit den Parametern.

### 4. Population und Pareto-Front plotten

Ergänzen Sie die Visualisierung der Population nach der Optimierung. **Kann man die Pareto-Front erkennen?** Pymoo bietet Funktionen zum Plotten der bekannten Pareto-Front einiger Testfunktionen — plotten Sie aber bitte die Ergebnisse Ihrer **eigenen** Optimierung.

:::quiz{src="05-04-aufgabenblatt-5.quiz.json"}
:::