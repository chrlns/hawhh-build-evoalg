The **differential evolution algorithm** (DE) is a generic genetic optimization algorithm that works particularly well with **nonlinear and non-differentiable cost functions**.

Like most evolutionary algorithms, DE is population-based and optimizes the *D*-dimensional individuals of the population over multiple generations:

```text
x_{i,G}   with  i = 1..NP,  G = 1..G_max
```

Thus, in each generation, *NP* individuals are optimized over up to *G_max* generations. DE also consists of the individual steps **mutation, inheritance, and selection**, where the individual steps show clear differences from the classical GA.

```text
Require: F ∈ (0, 2]     (weighting factor / step size)
Require: CR ∈ (0, 1]    (Crossover Rate)
Population := {NP random individuals x_i}
WHILE termination criterion not met
    FOR each x_i
        Mutate x_i with F and randomly chosen x_r1, x_r2, x_r3 into v_i
        Generate test vector u_i from v_i with CR
        IF f(u_i) < f(x_i)
            x_i := u_i
        END IF
    END FOR
END WHILE
```