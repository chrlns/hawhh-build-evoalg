:::figure{src="hillclimbing-lokale-optima.svg" alt="Fitness landscape with several local and one global optimum: hill climbing gets stuck at the local optimum"}
:::

```text
WHILE summit not reached
    CHOOSE direction with highest slope
    TAKE step in chosen direction
END WHILE
```

This algorithm comes to an end, provided that there actually is a summit: in every step we choose the direction that brings us closer to the summit. On an infinite plane without any elevation, however, the approach would not work.

The description is imprecise, though: how do we know when we have reached the summit? And how do we choose the direction with the highest slope? Turning in every possible direction and checking the slope would be laborious and slow.

An alternative: as soon as we have found a direction with any positive slope, we simply keep walking and only choose a new direction when the current direction no longer goes uphill. Instead of an exhaustive search, it suffices if the new direction is *roughly* better — we accept it even if it is not optimal. This is called a **heuristic**. We can choose a new direction randomly (*randomization*) or derive it from the current direction.

```text
WHILE a direction d with positive slope exists
    TAKE n steps in chosen direction
    CHOOSE heuristically new direction d_h with slope(d_h) > slope(d)
    d := d_h
END WHILE
```
