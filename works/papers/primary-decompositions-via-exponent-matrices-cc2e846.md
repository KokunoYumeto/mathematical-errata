# Primary decompositions via exponent matrices

Jacob Miller

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## ART-E11

**Reported** · missing restriction

§2.1, p. 2 · uniqueness of irreducible components

*Version*  
arXiv:2609.25409v1

**Reading or claim**

~~~~text
In a Noetherian ring, the number of irreducible factors in an irredundant decomposition is invariant. The factors themselves need not be unique, even for a monomial ideal.
~~~~

**Correction or proposal**

~~~~text
For the uniqueness assertion restrict to irredundant decompositions into irreducible monomial ideals. The example concerns the scope of the introductory sentence. Theorem 3.1 gives a separate construction of primary components.
~~~~

**Evidence**

~~~~text
In k[x,y], write m=(x,y). Both (y,x²) ∩ (x,y²) and (y,x²) ∩ (x+y,y²) equal m². Modulo m² the two factors in each pair span distinct lines in m/m². Their intersection is zero there, and neither line contains the other. Each quotient by a factor is k[t]/(t²). Its only nonzero proper ideal is (t), so zero is irreducible in the quotient. Both decompositions are therefore irredundant and irreducible. The second uses a nonmonomial component.
~~~~

**Attribution**  
Janko Böhm, Computer Algebra, Example 7.2.9, printed p. 186, gives the example up to exchanging x and y. See also Miller and Sturmfels, Combinatorial Commutative Algebra, §5.2.

[Source](../../SOURCES.md#src-94999b180ae371) · Finding 11 · lines 90–94 · [Original passage or record](https://arxiv.org/abs/2609.25409v1)

**External comparison**  
[Google Formal Papers](https://github.com/google-deepmind/formal-papers-2026/blob/704d409a167f1834d9c4b31e8c03bba27373ed83/arxiv/2609.25409/README.md) · The first note concerns the same sentence in §2.1, the same square of the maximal ideal and the restriction to monomial factors.

**External comparison**  
[Earlier example](https://agag-jboehm.math.rptu.de/~boehm/lehre/1213_CA/ca.pdf#page=196) · Janko Böhm, Computer Algebra, Example 7.2.9. The example agrees after exchanging x and y.
