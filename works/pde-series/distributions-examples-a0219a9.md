# Distributions: examples

Paul Garrett

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## PDE10-S10_GJ242_GARRETT_03

**Documented** · Wrong sequence argument in proof bound

Section 5, p. 9, first bound in the sentence immediately after the displayed difference identity.

*Version*  
05 · 2021

**Reading or claim**

~~~~text
In the separate-to-joint continuity proof, \(x_n\to x_0\) in \(X\) and \(y_n\to y_0\) in \(Y\), with \(X,Y\) Fr\'echet and \(\beta\) separately continuous and bilinear. After the correct identity \[\beta(x_n,y_n)-\beta(x_0,y_0)=\beta(x_n-x_0,y_n)+\beta(x_0,y_n-y_0),\] the following sentence bounds \(\beta(x_n-x_0,y_0)\) as the first term. The displayed identity instead requires the moving second argument \(y_n\).
~~~~

**Correction or proposal**

~~~~text
In that one post-display first-term bound, replace \(y_0\) by \(y_n\). More explicitly, define \(b_n(x)=\beta(x,y_n)\). The preceding uniform-equicontinuity argument gives \(b_n(x_n-x_0)\to0\), while separate continuity gives \(\beta(x_0,y_n-y_0)\to0\). These are precisely the two terms in the correct difference identity.
~~~~

**Evidence**

~~~~text
The two expressions are not identical. For scalar multiplication \(\beta(x,y)=xy\), take \(x_0=y_0=0\) and \(x_n=y_n=1/n\). The printed fixed-argument expression is zero, while the actual first term is \(1/n^2\). This diagnoses the proof reference; it does not refute the joint-continuity conclusion.
~~~~

**Scope**  
What still holds: The theorem and its Banach–Steinhaus route remain valid; the preceding equicontinuity is already sufficient for the required moving-argument bound. The current unit supplies a direct closed-set Baire proof and does not rely on the misindexed sentence.

**Attribution**  
The independent observations identify the fixed argument in the post-display bound, while the actual difference identity requires the moving sequence argument. The scalar example distinguishes the two terms, and the already established equicontinuity proves the corrected bound. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GJ242\_GARRETT\_03

## PDE10-S9_EJ190_GARRETT_NORMALIZATION

**Documented** · missing uniqueness normalization

Theorem 8.1, printed p. 17, first sentence and proof line

*Version*  
06 · 2021

**Reading or claim**

~~~~text
There is claimed to be a unique distribution with the specified rotation character and positive homogeneity degree, without a normalization; the proof is explicitly unfinished.
~~~~

**Correction or proposal**

~~~~text
Uniqueness requires a normalization, such as prescribing the restriction off the origin when that extension exists. The valid degree/character formulas for point derivatives do not by themselves imply an unnormalized unique distribution.
~~~~

**Evidence**

~~~~text
For character \(n=0\) and degree \(s=0\), regular distributions \(1\) and \(2\) both obey the stated covariance conditions. Thus an unnormalized unique distribution is impossible. Root read complete native pp. 1,15,16,17 and actual pp. 16,17. The unfinished proof is a scope limitation of this finding, not a second claimed defect or a certification of a normalized general theorem.
~~~~

**Scope**  
What still holds: A precise normalization defect in the broad theorem wording and a proof-status limitation. The proved Theorem 7.1 point-jet classification and the correctly stated degrees/characters remain usable. No general refutation of homogeneous extension theory is claimed.

**Attribution**  
Neither a human-expert review nor a formal-machine verification is recorded. Discovery and any official prior correction are distinguished in the evidence. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EJ190\_GARRETT\_NORMALIZATION

## PDE9-S9_EJ190_GARRETT_NORMALIZATION

**Documented** · missing uniqueness normalization

Theorem 8.1, printed p. 17, first sentence and proof line

*Version*  
06 · 2021

**Reading or claim**

~~~~text
There is claimed to be a unique distribution with the specified rotation character and positive homogeneity degree, without a normalization; the proof is explicitly unfinished.
~~~~

**Correction or proposal**

~~~~text
Uniqueness requires a normalization, such as prescribing the restriction off the origin when that extension exists. The valid degree/character formulas for point derivatives do not by themselves imply an unnormalized unique distribution.
~~~~

**Evidence**

~~~~text
For character \(n=0\) and degree \(s=0\), regular distributions \(1\) and \(2\) both obey the stated covariance conditions. Thus an unnormalized unique distribution is impossible. Root read complete native pp. 1,15,16,17 and actual pp. 16,17. The unfinished proof is a scope limitation of this finding, not a second claimed defect or a certification of a normalized general theorem.
~~~~

**Scope**  
What still holds: A precise normalization defect in the broad theorem wording and a proof-status limitation. The proved Theorem 7.1 point-jet classification and the correctly stated degrees/characters remain usable. No general refutation of homogeneous extension theory is claimed.

**Attribution**  
Neither a human-expert review nor a formal-machine verification is recorded. Discovery and any official prior correction are distinguished in the evidence. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EJ190\_GARRETT\_NORMALIZATION
