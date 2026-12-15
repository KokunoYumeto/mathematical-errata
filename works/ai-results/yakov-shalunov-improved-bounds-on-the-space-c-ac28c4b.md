# Yakov Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, arXiv:2504.20950v2

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## AIR-f137-spine

**Documented** · Example and predecessor count

Footnote 7 p. 7, main.tex 269

*Version*  
Yakov Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, arXiv:2504.20950v2

**Reading or claim**

~~~~text
The extra edges are indexed by \(k<t,\ b\mid k\) and the final indegree is given as \(t-1\).
~~~~

**Correction or proposal**

~~~~text
Use \(k=ib\) for \(0\le i<t\) to obtain \(t\) predecessors, \(t-1\) nonadjacent. The general bound for block \(j\) is \(\min(d|B_j|,j)\).
~~~~

**Evidence**

~~~~text
At \(d=2,d'=3,b=5,s=25,t=4\) only \(k=0\) works, giving two predecessors including the spine.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f137:spine

## AIR-f137-layers

**Documented** · Layer bound false, floor may vanish

Lemma 3.1 pp. 5–8, main.tex 236–242, 260–269, 340

*Version*  
Yakov Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, arXiv:2504.20950v2

**Reading or claim**

~~~~text
The layer count is at most \(ds/((d'-1)b)\) and the initial block size is \(\lfloor b(d'-1)/d\rfloor\).
~~~~

**Correction or proposal**

~~~~text
Use \(b_0=\min(b,\lfloor bd'/d\rfloor)\) and at most \(2\lceil s/b_0\rceil-1\) layers by alternate original layers and incoming batches. For \(d=d'=2\) use \(b_0=\lceil b/2\rceil\) on consecutive layers, so height remains below \(2s/b\). The circuit application survives.
~~~~

**Evidence**

~~~~text
Take the directed path \(0,1,2\) with \(0\to2\), \(d=2,d'=3,b=2\). Every subdivision is connected and needs at least two blocks, hence two layers, exceeding \(3/2\). At \(d=d'=2,b=1\) the proposed initial size is zero. Even a positive floor need not give equality.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f137:layers

## AIR-f137-cable

**Documented** · Index slips

§3.1 and §3.2 p. 8, main.tex 322–324 and size analysis

*Version*  
Yakov Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, arXiv:2504.20950v2

**Reading or claim**

~~~~text
A one-based cable uses index \(\lfloor r/b\rfloor\) and the first vertex is indexed by \(jb\).
~~~~

**Correction or proposal**

~~~~text
Use \(\lceil r/b\rceil\) and \(v_{jb_0}\).
~~~~

**Evidence**

~~~~text
For \(b=3,r=1\) the cable index is zero. At \(d=d'=2,b=3\) the initial size is one.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f137:cable
