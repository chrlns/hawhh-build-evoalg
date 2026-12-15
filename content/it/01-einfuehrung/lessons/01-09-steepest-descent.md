Lasciamo l'immagine dell'alpinista e formuliamo l'algoritmo in generale. Sia `f` una funzione **unimodale** con `f: ℝⁿ → ℝ`, per la quale si cerca un `x` tale che `f(x)` diventi minima. Formuliamo il problema come problema di minimizzazione: min<sub>x</sub> `f(x)` — concretamente non cerchiamo la cima, ma la valle più profonda.

La variante *steepest descent hill climbing* fa in ogni dimensione un piccolo passo casuale nell'intervallo ±ε e sceglie la direzione della discesa più ripida:

```text
x₀ := x ∈ ℝⁿ
ε    := piccola ampiezza del passo
MENTRE condizione di arresto non raggiunta
    PER q in [1, n]           // piccolo passo in ogni direzione
        ξ ~ U(−ε, ε)          // piccola grandezza di passo casuale
        x_q := x₀
        x_q[q] := x_q[q] + ξ
    FINE PER
    x* := ARGMIN su tutti i x_q di f(x_q)   // discesa più ripida
    SE f(x*) < f(x₀)
        x₀ := x*               // direzione di discesa trovata
    ALTRIMENTI
        Arresto: minimo (locale) raggiunto
        x₀ potrebbe essere reimpostato casualmente per continuare altrove
    FINE SE
FINE MENTRE
```

L'euristica sta nella scelta dell'**ampiezza del passo** ε: passi molto piccoli raggiungono il minimo con maggiore precisione, ma richiedono molte iterazioni. Passi troppo grandi salteranno forse oltre l'obiettivo, ma si avvicinano più rapidamente al minimo. Numerosi miglioramenti sono possibili, per esempio un adattamento dinamico dell'ampiezza del passo o la selezione casuale di singole dimensioni.