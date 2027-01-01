# The test with advance notice

[Science guide](README.md) · [Next](loss.md)

## One-sided discrimination

There are n calls in ordinary time order. At each call the tester supplies one qubit and the apparatus applies a rotation U in SU(2). In the common case the same unknown U acts every time. In the fresh case the rotations are independent Haar draws. After each use the output qubit is independently erased with probability p. Erasure traces out the system and returns an orthogonal flag. Otherwise the tester receives the rotated qubit. The next input can depend on all available systems and flags. The tester may use a reference register, entangled inputs and arbitrary quantum memory. A strategy stopping early can use dummy inputs on the remaining calls.

Accept means report consistency with a common rotation. Require acceptance with probability one for every common U. Let Bₙ(p) be the least acceptance probability under fresh rotations, averaging the latter and all flags. The [main result](loss.md) determines its order. First allow the complete erasure pattern to be known before use. For fixed k surviving calls, the optimal false acceptance is

> `bₖ = (ceil(k/2)+1) / [2^k binomial(k,floor(k/2))].`

In particular b₀ and b₁ are one. A single survivor carries no evidence against the entire family of common rotations. Erased calls are trace maps for either hypothesis, even on inputs entangled with memory. Their rotations drop out by invariance of partial trace. With the pattern fixed, their known operations can be absorbed into private processing.

## A positive test on k rotation operators

Use the unnormalized Choi vector of a unitary, formed by applying it to one half of the vector Σₓ |x〉|x〉. Let J(U) be its outer product. A test with feedback still has acceptance probability

> `tr[T (J(U₁) ⊗ ... ⊗ J(Uₖ))]     for one positive operator T.`

To see positivity directly, purify the initial state and expand the strategy in local Kraus matrices including the square root of the final accept effect. For each internal history and terminal basis amplitude, contraction of the circuit gives a linear functional of the tensor product of the k vectorized unitary matrices. Each matrix occurs exactly once in the amplitude. Square its modulus and sum over the terminal basis and Kraus labels. The sum of the corresponding positive outer products is T. Classical control only changes the known matrices in each term. A continuous outcome gives the same argument with an integral. This uses ordinary channel slots, with no coherent bypass of an unknown unitary.

Under independent Haar rotations the average Choi operator is I/2^k on the 4^k-dimensional space. For the common case average over one U to obtain Cₖ. Every admissible tester must accept this average with probability one. If Cₖ ≤ λ I then 1 ≤ λ tr T, so the fresh acceptance is at least 1/(2^k λ).

## The largest eigenvalue

Decompose k qubits into spin-j sectors Vⱼ tensor Mⱼ. The collective action is the spin-j matrix on Vⱼ and identity on Mⱼ. Put dⱼ = 2j+1 and mⱼ = dim Mⱼ. Here j ranges from zero or one half to k/2 in unit steps. Counting basis vectors of fixed magnetic weight and subtracting the next weight count gives

> `mⱼ = binomial(k,k/2−j) − binomial(k,k/2−j−1),`  
> `mⱼ/dⱼ = binomial(k,k/2−j) / (k/2+j+1),`

where invalid binomial coefficients vanish. Indeed each spin-j copy contributes one vector for each magnetic weight from −j to j.

Use the corresponding conjugate input basis in the Choi space. The common Choi vector is a sum over j of the vectorized spin-j rotation times the vectorized identity on the multiplicity space. Orthogonality of inequivalent irreducible matrix elements kills cross terms between different spins on Haar averaging. Within a spin sector the average outer product of the rotation vector is identity on its dⱼ² matrix entries divided by dⱼ. The multiplicity vector is unchanged and has squared norm mⱼ. Thus the nonzero eigenvalue on that block is mⱼ/dⱼ. This maximum occurs at the smallest j because the numerator decreases and the denominator increases. Inserting it in the positive-test bound gives bₖ.

## Attainment if k is known in advance

On the k usable qubits take that least-spin sector. Fix one unit vector in Vⱼ and maximally entangle Mⱼ with a private reference of dimension mⱼ. Accept the subspace consisting of arbitrary Vⱼ tensored with that same entangled vector on the multiplicity and reference. Its dimension is dⱼ. Every common rotation is accepted. Independent rotations completely depolarize the usable qubits, leaving a maximally mixed joint state of dimension 2^k mⱼ. The rank fraction equals bₖ. For k = 0 always accept. This achieves the bound even against a tester allowed feedback in the informed problem.
