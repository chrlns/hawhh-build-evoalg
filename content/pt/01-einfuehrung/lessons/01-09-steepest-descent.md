Vamos nos despedir da imagem do alpinista e formular o algoritmo de forma geral. Seja `f` uma função **unimodal** com `f: ℝⁿ → ℝ`, para a qual se procura um `x` tal que `f(x)` se torne mínima. Formulamos o problema como um problema de minimização: min<sub>x</sub> `f(x)` — em termos visuais, não procuramos o pico, mas o vale mais profundo.

A variante *steepest descent hill climbing* dá em cada dimensão um pequeno passo aleatório na faixa ±ε e escolhe a direção da descida mais íngreme:

```text
x₀ := x ∈ ℝⁿ
ε    := passo pequeno
ENQUANTO condição de parada não atingida
    PARA q em [1, n]           // passo pequeno em cada direção
        ξ ~ U(−ε, ε)          // tamanho de passo pequeno e aleatório
        x_q := x₀
        x_q[q] := x_q[q] + ξ
    FIM PARA
    x* := ARGMIN sobre todos os x_q de f(x_q)   // descida mais íngreme
    SE f(x*) < f(x₀)
        x₀ := x*               // direção de descida encontrada
    SENÃO
        Parada: mínimo (local) atingido
        x₀ pode ser redefinido aleatoriamente para continuar em outro lugar
    FIM SE
FIM ENQUANTO
```

A heurística está na escolha do **tamanho do passo** ε: passos muito pequenos atingem o mínimo com mais precisão, mas precisam de muitas iterações. Passos grandes demais podem saltar além do objetivo, mas chegam mais rapidamente às proximidades do mínimo. Diversas melhorias são possíveis, por exemplo, um ajuste dinâmico do tamanho do passo ou a seleção aleatória de dimensões individuais.