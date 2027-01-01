# Finite checks

[Scientific account](../science/README.md) · [Source](check.py)

Use Python 3.10 or newer and its standard library. From the repository root, run

> `python3 verification/check.py`

Expected output

> `Singlet marginal, tilted binomial and finite bounds verified`

The test traces out one arm of a singlet and checks the binomial averaging and finite upper and lower bounds using rational arithmetic through twenty calls. The assertions cover the examples in the code. See the linked proofs for the general statements and limits.
