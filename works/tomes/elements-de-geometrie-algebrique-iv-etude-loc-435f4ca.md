# Éléments de géométrie algébrique IV. Étude locale des schémas et des morphismes de schémas (troisième partie)

A. Grothendieck (rédigés avec la collaboration de J. Dieudonné)

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T1-IN18-EGA-IV-15.6.4-FIBRE-INDEX

**Documented** · error

Proposition (15.6.4), last paragraph of the proof, p. 238: “mais f^{-1}(y′) est géométriquement réduit sur k(y′), et a fortiori réduit”

*Version*  
Publ. Math. IHÉS 28 (1966), 5–255. Read on the 600 dpi scan of the print, p. 238, and in our French transcription (ega-fr, ega4-15-fr.tex), which has the same reading

**Reading or claim**

~~~~text
After the reduction to the case where Y is the spectrum of a discrete valuation ring, with closed point y and generic point y′, and to X^0_y = f^{-1}(y), the proof says that f^{-1}(y′) is geometrically reduced over k(y′), and a fortiori reduced, and then applies Lemma (15.5.6). The reduction gives no information on the generic fibre f^{-1}(y′), and Lemma (15.5.6), p. 233, asks for the closed fibre to be reduced (X connected, f open, f^{-1}(a) reduced for the closed point a; conclusion: f^{-1}(b) connected).
~~~~

**Correction or proposal**

~~~~text
Read f^{-1}(y) and k(y): the closed fibre f^{-1}(y) = X^0_y is geometrically reduced over k(y), the hypothesis carried through the reduction, hence reduced, and f is open at its points; Lemma (15.5.6) then gives the conclusion.
~~~~

**Evidence**

~~~~text
Reducedness of the closed fibre does not pass to the generic fibre. For a discrete valuation ring A with uniformizer t and fraction field K, the algebra A[x, z]/(z^2, (tx − 1)z) is A[x] ⊕ K·z as an A-module, hence flat, and it is of finite presentation; its closed fibre is k[x], reduced, and its generic fibre K[x, z]/(z^2, (tx − 1)z) contains the nonzero nilpotent z. So the printed sentence asserts what the proof has not established, and with the closed fibre in its place the argument is complete.
~~~~

**Scope**  
What still holds: Proposition (15.6.4) and its proof, with the closed fibre in the last step. Not checked for this record: whether the authors’ errata in the later parts of EGA IV mention this sentence; the series run’s table says they correct (15.5.6.1) and not this passage.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the series run for Book I, Tome A (December 2026). Its findings appendix gave the point as a reading of our transcription, without comparing the print; the series run’s table of 16 December 2026 records the same reading in the print. On 18 December 2026 Anthropic Claude Opus 5.5 at effort max read p. 238 on the 600 dpi scan of the print and Lemma (15.5.6) on p. 233, and checked the example. No human expert has checked it.

[Source](../../SOURCES.md#src-af36dd1336990e) · sf:ega-15-6-4 · [Original passage or record](https://www.numdam.org/item/PMIHES_1966__28__5_0/)
