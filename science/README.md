# Testing rotation memory through erasures

Can a receiver tell whether the same unknown polarization rotation persists when a random subset of the output qubits disappears?

One probe in the full spin-zero sector detects fresh rotations at the best exponential rate and polynomial order, even against protocols that adapt to every loss flag. The receiver never rejects a fixed common rotation.

1. [The test with advance notice](survivors.md) — the exact test when survivor positions are known
2. [One probe for every erasure pattern](loss.md) — the cost of learning the flags after transmission

The two hypotheses are a single fixed SU(2) qubit rotation and independent fresh Haar rotations. A flag announces each independent erasure after the call. The tester has arbitrary noiseless private memory and no access to the lost outputs. The result assumes perfect acceptance for every common rotation.

[Overview](../README.md) · [Related work](../references/README.md) · [Checks](../verification/README.md)
