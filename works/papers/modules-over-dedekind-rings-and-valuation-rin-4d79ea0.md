# Modules over Dedekind rings and valuation rings

Irving Kaplansky

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## ART-E19

**Reported** · source qualification

Theorem 14, pp. 339–340

*Version*  
1952

**Reading or claim**

~~~~text
The statement that a generator with smallest annihilator among an arbitrary finite generating list necessarily spans a pure submodule is false. Let A be a maximal valuation ring with value group Z×Z lexicographic, J the prime of elements with positive first valuation coordinate, and s have value(0,1). In M=A/J, the generating list(s,1) has equal annihilators J. But sM is not pure: its intersection with sM is sM, whereas s(sM)=s²M is strictly smaller. A full Hahn field with this value group supplies such a maximal valuation ring. This refutes the indicated selection inference, not the cyclic-decomposition theorem.
~~~~

**Evidence**

~~~~text
Put J=Ann(M), the minimum of the finitely many generator annihilators. Some generator x with annihilator J cannot be replaced within x+mM by an element with larger annihilator: otherwise replace all generators having annihilator J, retain the others, and apply Nakayama. The new list still generates M but the intersection of its finitely many linearly ordered annihilators strictly contains J, a contradiction. If bx=az violates purity of Ax, comparability gives a=bc with c in m and b not in J. Then b(x−cz)=0, while x−cz is congruent to x modulo mM and has annihilator strictly containing J. This is impossible by the choice of x. The original correct annihilator-preserving congruence lift then splits this pure cyclic submodule after induction on the quotient.
~~~~

[Source](../../SOURCES.md#src-94999b180ae371) · Finding 19 · lines 167–169
