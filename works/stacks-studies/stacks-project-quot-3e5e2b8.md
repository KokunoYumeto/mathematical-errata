# Stacks Project · quot

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## TAG-24614171237

**Reported** · tagged passage

0DLD · quot.tex · 5111-5118 · quot-lemma-complexes

*Version*  
2026-11-28

**Reading or claim**

~~~~text
E is S-perfect; for every point s in S, Ext^i_(O_(X_s))(E_s,E_s)=0 for i<0.
~~~~

**Correction or proposal**

~~~~text
E is Y-perfect; for every point y in Y, Ext^i_(O_(X_y))(E_y,E_y)=0 for i<0.
~~~~

**Evidence**

~~~~text
Set S=Spec(k),A=k[epsilon]/(epsilon^2),X=Y=Spec(A),f=id,and E the coherent A-module k=A/(epsilon) in degree0. The identity f is proper,flat and finitely presented.0DKP makes E S-perfect, and its negative self-Ext over X_s=X is zero because it is a module in degree0. For V=Spec(k) to Y, the free resolution with every differential multiplication by epsilon gives E_V=k derived-tensor_A k with one copy of k in every degree<=0 and zero differential. There is a nonzero degree-minus-one self-map: as a chain map E_V to E_V[-1], use identity from the degree0 copy to the degree0 copy of E_V[-1] and zero in all other degrees. Zero differentials make this map non-null-homotopic, so Ext^-1(E_V,E_V) is nonzero, contradicting(b). The preceding0DLC uses Y-perfectness and points of Y and proves the corrected statement by K=E. This is an explicit counterexample to the printed base choice, not a proof audit of the chapter.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 25 · [Original passage or record](https://stacks.math.columbia.edu/tag/0DLD)
