# Stacks Project · etale-cohomology

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 reported

## TAG-ffb9103be41

**Reported** · tagged passage

0DV3 · etale-cohomology.tex · 8984 · etale-cohomology-lemma-profinite-group-cohomology-torsion

*Version*  
2026-11-28

**Reading or claim**

~~~~text
H^i(G,M)=0 if M is a Q-vector space.
~~~~

**Correction or proposal**

~~~~text
For i>0, H^i(G,M)=0 if M is a Q-vector space.
~~~~

**Evidence**

~~~~text
The positive-degree range is printed in item(1), but item(2) does not repeat it. Taking the trivial profinite group and the trivial module Q gives H^0(G,Q)=Q by the preceding definition04JR. Explicitly carrying i>0 into item(2) makes the intended range unambiguous. This records a statement-scope correction; the source remains unchanged.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 24 · [Original passage or record](https://stacks.math.columbia.edu/tag/0DV3)

## TAG-0557b1f9bdf

**Reported** · tagged passage

0DV7 · etale-cohomology.tex · 10557 · etale-cohomology-lemma-nonvanishing-inherited

*Version*  
2026-11-28

**Reading or claim**

~~~~text
$\mathcal{G}$ we can take $\mathcal{F} = g^{-1}\mathcal{F}$
~~~~

**Correction or proposal**

~~~~text
$\mathcal{G}$ we can take $\mathcal{F} = g^{-1}\mathcal{G}$, where $g:X\to S$ is the structure map.
~~~~

**Evidence**

~~~~text
The preceding quantified G is a sheaf on S and the desired F is on X. The inverse-image functor g^{-1}:Ab(S_etale)->Ab(X_etale) applies to G; the printed right-hand F is the desired sheaf on X, so the stated expression has the wrong input site and is self-referential. This is a typed correction to the final construction clause, not a claim to have audited the equivalence proof.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 20 · [Original passage or record](https://stacks.math.columbia.edu/tag/0DV7)

## TAG-688b0fee8c6

**Reported** · tagged passage

0F1J · etale-cohomology.tex · 20867 · lemma-punctual-base-change-upgrade

*Version*  
2026-11-30

**Reading or claim**

~~~~text
R^qh_*(\rho_i^{-1}e^{-1}\mathcal{F})
~~~~

**Correction or proposal**

~~~~text
R^qh_*(\rho_{i,*}\rho_i^{-1}e^{-1}\mathcal{F})
~~~~

**Evidence**

~~~~text
The inner sheaf is on Y_i, while h has source Y. Exact finite pushforward rho_{i,*} is needed; Leray for h composed with rho_i then gives the next displayed term. This is separate from the0F1N flat-model omission.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 33 · [Original passage or record](https://stacks.math.columbia.edu/tag/0F1J)

## TAG-e7cb49f56f6

**Reported** · tagged passage

0F1N · etale-cohomology.tex · 20919-20934 · lemma-punctual-base-change-upgrade-unbounded

*Version*  
2026-11-30

**Reading or claim**

~~~~text
For $F$ we choose a bounded above complex of flat(!) sheaves of $\mathbf{Z}/n\mathbf{Z}$-modules.
~~~~

**Correction or proposal**

~~~~text
Choose bounded-above flat representatives in both variables, then finite brutal lower truncations and successive homotopy colimits.
~~~~

**Evidence**

~~~~text
0F1J requires a lower Tor bound on E. A bounded complex of arbitrary terms does not ensure it. 03EW and05T7 give the flat models. The cited theorem statements are unchanged.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 32 · [Original passage or record](https://stacks.math.columbia.edu/tag/0F1N)
