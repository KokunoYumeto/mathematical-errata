# Classification of Certain 6-Manifolds

D. G. Andrus

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## S6-IIIE03

**Documented** · subsection: Two formulas in Andrus's torsion classification

Chapter 5, Lemma 5, p. 40, and Theorem 5.2, Case 2, p. 44

*Version*  
M.Sc. thesis, McMaster University, January 1977; https://hdl.handle.net/11375/9107

**Reading or claim**

~~~~text
In the January 1977 thesis version of Andrus
manAndrus77 (Chapter 5, Lemma 5, p. 40, and Theorem 5.2, Case 2, p. 44),
two formulas require correction. Neither changes the classification
statement on p.~42 or its order-two applications in
statements of the paper.

The first coefficient in Lemma~5.
For $n\equiv2\pmod4$ and $3\mid n$, the first hypothesis must read
\[
 a=a'+(3k-\ell)n/6,
 \qquad b=b'+\ell n,
\]
with $a'$ in the first equation. The printed $b'$ there makes the
assertion false: $n=6$, $k=\ell=0$, $a'=1$, $b'=0$ would identify
$M(0,0,6)$ with $M(1,0,6)$. Theorem~4.1, pp.~30--31, gives their
Pontryagin cubing values as $0$ and $6$ in $\mathbb Z/18$.
Changing a degree-two generator multiplies the latter by the cube
of a unit modulo six, leaving $6$ or $12$, never zero.
The proof of Lemma~5 on p.~41 uses $a=a'+\cdots$ in both parity
cases and proves precisely the corrected hypothesis.

The generator multiplier in Case~2.
The equality $4b+\ell n=4b'$ at the start of p.~44 must be
$4b+\ell n=4mb'$, as in equation~(2) on p.~42. Both subsequent
occurrences of $b+\ell'n=b'$ must similarly retain the factor
$m$ on the right. For example,
\[
 n=2,\quad m=3,\quad a=4,\quad b=3,\quad
 a'=0,\quad b'=1,\quad k=\ell=0
\]
satisfy $6a+b=m^3(6a'+b')$ and $4b=4mb'$, whereas the printed
second equality would give $12=4$. The intervening calculation
already retains $m$: since $m$ is odd and $n/2$ is odd, it gives
$4\mid\ell$. With $\ell=4\ell'$ the corrected pair is
\[
 a+(k-\ell')n/6=m^3a'+(m^3-m)b'/6,
 \qquad b+\ell'n=mb'.
\]
Because $3\nmid n$ in this case, $3\mid k-\ell'$, so these are
integral equations. They are exactly the equations needed for
Lemma~3 on p.~40, followed by Lemmas~1 and~2 as in the source.

Two model readers, each using GPT-6 Astra (OpenAI), ChatGPT Pro mode,
independently checked original pp.~30--31, 40--42 and~44, the
counterchecks above, and the corrected substitutions into Lemma~3.
The authoring reader also read the complete local proof of
Theorem~5.2 on pp.~42--46. The independent reading did not cover
pp.~43 and 45--46 or the earlier surgery proofs, and neither
reading reconstructs every earlier surgery argument in the thesis.
No human expert review is recorded.
~~~~

**Scope**  
Printed as subsection 28.2 on p. 762 of Paper III (v2).

**Attribution**  
The note states its own check: Two model readers, each using GPT-6 Astra (OpenAI), ChatGPT Pro mode, independently checked original pp. 30–31, 40–42 and 44, the counterchecks above, and the corrected substitutions into Lemma 3. The authoring reader also read the complete local proof of Theorem 5.2 on pp. 42–46. The independent reading did not cover pp. 43 and 45–46 or the earlier surgery proofs, and neither reading reconstructs every earlier surgery argument in the thesis. No human expert review is recorded.

[Source](../../SOURCES.md#src-c311a6b5b61ce0) · IIIE03 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/III/v2/S6_series_III.pdf)
