# Thirty milestones

[Overview](../README.md) · [Source and bridge](bridge.md) · [Scientific account](../science/README.md)

The first 10 questions build the model needed to understand the result. The remaining 20 follow its proof and implications, from the exact test when survivor positions are known to the cost of learning the flags after transmission. Each step uses the preceding one unless a different dependency is listed.

## Background · [Source and worked example](bridge.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M01 | Start | Which physical alternatives differ? | Rotation persistence distinguishes the hypotheses even with unknown axes. |
| M02 | M01 | How is a fresh rotation chosen? | Independent Haar draws randomize every qubit separately. |
| M03 | M02 | What does an erasure reveal? | The flag gives a position while the original system is discarded. |
| M04 | M03 | What can feedback use? | All surviving outputs and earlier flags can guide future queries. |
| M05 | M04 | What must a no-miss test preserve? | Every common rotation must be accepted with certainty. |
| M06 | M05 | What is charged as an error? | The score averages false acceptance only under fresh rotations. |
| M07 | M06 | Why does one survivor fail? | A uniform common rotation looks identical to one fresh draw. |
| M08 | M07 | How can two survivors help? | The singlet is fixed by every collective rotation. |
| M09 | M08 | Why is one loss decisive for a pair? | Its reduced state fills the remaining qubit space. |
| M10 | M09 | What changes with more spins? | Distinct copies of each representation give a multiplicity register. |

## Results · [The test with advance notice](../science/survivors.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M11 | M10 | Why condition on positions? | Known erasures collapse to trace operations in the informed experiment. |
| M12 | M11 | How is a channel represented? | A vectorized rotation generates an unnormalized Choi projector. |
| M13 | M12 | Why are adaptive tests positive? | Each accepted amplitude contracts linearly with the joint vectorization. |
| M14 | M13 | What is the fresh average? | Independent rotations give an identity operator with the Choi normalization. |
| M15 | M14 | Why average the common case? | Perfect acceptance remains one on its Haar mixture. |
| M16 | M15 | Which eigenvalue matters? | The largest eigenvalue bounds any positive test against identity. |
| M17 | M16 | How does spin label the blocks? | A collective rotation acts only on the representation factors. |
| M18 | M17 | What counts a multiplicity? | Subtracting consecutive magnetic dimensions counts spin copies. |
| M19 | M18 | What survives averaging? | Matrix-element orthogonality retains a coherent multiplicity vector. |
| M20 | M19 | Which sector is best? | The smallest spin maximizes multiplicity divided by spin dimension. |
| M21 | M20 | How is the bound achieved? | A maximally entangled multiplicity reference leaves only the spin factor free. |

## Results · [One probe for every erasure pattern](../science/loss.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M22 | M21 | Why can a flag pattern be analyzed alone? | Every positive-probability pattern inherits perfect common acceptance. |
| M23 | M22 | What distribution governs the bound? | Exponential weighting tilts the binomial law toward additional losses. |
| M24 | M23 | Why does a polynomial remain? | The tilted survivor count still grows linearly for fixed p below one. |
| M25 | M24 | Which single probe handles all patterns? | Use the full spin-zero space of the unerased input. |
| M26 | M25 | What becomes of its common state? | Trace out the actual erased subsystem independently of call order. |
| M27 | M26 | Why is support testing economical? | The dimension discarded bounds the remaining common rank. |
| M28 | M27 | How does the fresh score follow? | Joint depolarization makes the rank fraction exact for each pattern. |
| M29 | M28 | Where do the bounds meet? | The reference dimension produces exactly the polynomial order of the converse. |
| M30 | M29 | What resources make this possible? | A large protected reference and collective readout replace feedback at the stated order. |
