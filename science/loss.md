# One probe for every erasure pattern

[Science guide](README.md) · [Checks](../verification/README.md)

## Fixed erasure probability

For each fixed 0 ≤ p < 1, there are positive constants depending only on p such that, for all sufficiently large n,

> `cₚ n^(3/2) aⁿ ≤ Bₙ(p) ≤ Cₚ n^(3/2) aⁿ,      a = (1+3p)/4.`

The [one-sided error constraint](survivors.md) is crucial. A test accepting all common rotations must accept every positive-probability flag pattern under each such rotation, since an average of numbers bounded by one equals one only at that endpoint. This also covers p = 0 on its unique pattern. For p = 1 there is no information and Bₙ(1) = 1.

## Converse with adaptive inputs

Condition on a surviving set of size k. The flags are independent of all rotations and the tester’s operations, so conditioning does not reweight the unknown rotations. Give those positions to the tester at the start. Even with this extra information its fresh acceptance is at least bₖ by the [survivor calculation](survivors.md). Averaging gives

> `Bₙ(p) ≥ E b_K,          K distributed as Binomial(n,1−p).`

The central binomial estimate from Stirling’s formula gives bₖ between two absolute positive multiples of (k+1)^(3/2) 4^(−k), also at k = 0 by adjusting the constants. For every function f on the possible counts,

> `E[4^(−K) f(K)] = aⁿ E f(L),       L distributed as Binomial(n,q),`  
> `q = (1−p)/(1+3p).`

This follows by multiplying the probability of each success by one quarter before normalizing the binomial expansion. For fixed p < 1, q is positive. Convexity bounds E(L+1)^(3/2) from below by (nq+1)^(3/2), and the deterministic upper bound is (n+1)^(3/2). This proves the lower estimate. Plugging a typical survivor count into bₖ instead would give the wrong exponential factor, because rare patterns with additional losses receive larger weight.

## One input chosen before any flag

Take even n. Let r = binomial(n,n/2)/(n/2+1), the dimension of the spin-zero subspace. Prepare a maximally entangled state between that subspace of the n input qubits and a noiseless r-dimensional reference. The state can be specified by any orthonormal basis of spin-zero vectors, paired equally with reference basis states. Send the n qubits in order without using feedback. This is a parallel strategy implemented in sequential slots.

A common rotation fixes every spin-zero vector. For any pattern of e erased qubits and k = n−e survivors, the received joint state in the common case is the partial trace of the original pure probe over the erased positions. This remains true if the erasures occur before the last use, because the discarded systems do not participate again. Compute this known marginal from the flag pattern and accept exactly its support. Its rank is at most 2^e, the Hilbert space dimension traced out. The test never misses.

Fresh rotations replace each surviving qubit by the maximally mixed state and destroy all correlations with the reference. The reference retains its maximally mixed state. The joint dimension is r 2^k. Thus the conditional false acceptance is at most

> `min(1, 2^e/(r 2^k)) = min(1, (2^n/r) 4^(−k)).`

Averaging the second expression without the minimum yields (2^n/r) aⁿ. Since 2^n/r is of order n^(3/2), the upper estimate follows. At odd n ignore one call using a dummy input. This costs only a fixed factor 1/a in the bound. The proof prices calls and loss, allowing a large reference and a collective final support measurement. It provides an order result for the uninformed problem, with no assertion of an exact leading constant at positive p.

## A two-call check

With two probes the spin-zero space has dimension one, so the input is a singlet. With both outputs the fresh state passes the singlet test with probability 1/4. After loss of one arm, the common state has full support on the other, which forces acceptance one. The same holds after two losses. Hence

> `B₂(p) = 1 − (3/4)(1−p)².`

This agrees with the informed lower bound for every p. A product of independent singlet tests on disjoint pairs is a valid longer protocol, but even at p = 0 its false acceptance is 2^(−n) for even n. The full multiplicity probe changes that exponent to a polynomial times 4^(−n).
