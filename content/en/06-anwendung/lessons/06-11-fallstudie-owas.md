## The Application

Goal: **detect harmful body postures** — captured sensorily with an **inertial motion-capture suit**.

Why is automation necessary? Manual observation is unreliable:

- **OWAS** (Ovako Working Posture Analysing System) evaluates a posture in **three categories: arms, back, legs**.
- Evaluation interval: every **30–60 seconds**.
- The inter-observer reliability was determined as part of a preliminary study [Lins 2020]. Comparison values from [Diego-Maz and Alcaide-Marzal 2014] show large fluctuations — for example, for the legs, only 66% to 98% agreement between observers.

## Approach: Classification Model with NEAT

Instead of manual OWAS evaluation, a **neuroevolutionary classification model** is trained: a network trained with **NEAT** assigns the suit data to body postures (compare [NEAT algorithm](04-07-neat-algorithmus.html)).

## Discussion

The classification results have room for improvement. Possible reasons:

- contradictions in the data,
- too little data,
- suit errors and calibration errors,
- the way clothing folds.

Approaches to improvement:

- more data …
- model constraints in the skeleton,
- binary classifiers.

* Bachelor's thesis by Tobias Bossert, University of Oldenburg.