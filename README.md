# Testing rotation memory through erasures

Can a receiver tell whether the same unknown polarization rotation persists when a random subset of the output qubits disappears?

**One probe in the full spin-zero sector detects fresh rotations at the best exponential rate and polynomial order, even against protocols that adapt to every loss flag. The receiver never rejects a fixed common rotation.**

| Scenario | Minimum probability of accepting fresh rotations as common |
| --- | --- |
| n calls and fixed 0 ≤ p < 1 | Of order n^(3/2) ((1+3p)/4)^n |
| k survivors known before probing | Exactly (ceil(k/2)+1) / (2^k binomial(k,floor(k/2))) |
| All calls erased | One |

The two hypotheses are a single fixed SU(2) qubit rotation and independent fresh Haar rotations. A flag announces each independent erasure after the call. The tester has arbitrary noiseless private memory and no access to the lost outputs. The result assumes perfect acceptance for every common rotation.

## Reading routes

- [Scientific account](science/README.md) · [The test with advance notice](science/survivors.md) · [One probe for every erasure pattern](science/loss.md)
- [Thirty milestones](learning/README.md) · [Background and worked example](learning/bridge.md)
- [Related work](references/README.md) · [Structured bibliography](references/works.json)
- [Verification](verification/README.md) · [Reader guide](llms.txt)

## Reproduce the finite checks

Run `python3 verification/check.py` from the repository root. Python 3.10 or newer and its standard library are sufficient. The test traces out one arm of a singlet and checks the binomial averaging and finite upper and lower bounds using rational arithmetic through twenty calls.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
