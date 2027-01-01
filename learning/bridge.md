# From the background to the result

[Milestones](README.md) · [Scientific account](../science/README.md)

## Starting point

Stephen D. Bartlett, Terry Rudolph and Robert W. Spekkens, [Reference frames, superselection rules, and quantum information](https://arxiv.org/pdf/quant-ph/0610030v3). Section III, especially equations (3.20)–(3.22), gives the spin decomposition, multiplicities and action of the collective twirl. The invariant subspace is the starting point for the probe.

Under a common rotation a pair of spin-one-half particles splits into a singlet and a triplet. The singlet spans a one-dimensional invariant subspace. If the receiver gets both particles it can check this subspace without learning an axis.

Losing one particle changes the correct accept operator. The surviving marginal of the singlet is maximally mixed, so accepting it without error requires accepting every state of the remaining qubit. With erasure probability one half, only one quarter of trials deliver both spins. The optimal false acceptance is therefore 3/4 + 1/16 = 13/16.

With many particles there are many orthogonal singlets. A reference can label them coherently. The [spin calculation](../science/survivors.md) first prices each known survivor count, and [the construction](../science/loss.md) shows how to come within a constant factor without knowing it.
