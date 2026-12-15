# The first translation in positive corank

OpenAI GPT-6 Astra (ChatGPT Pro mode), reconstruction of the anonymous formal development

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## RES-FR1

**Documented** · missing hypothesis

Proposition~\\ref{prop:outer-tight-ring} on tight axes for every extending formal flow. Compare the fixed variables in the formal definition, \\path{StableChartRefinement/PushedToricRefinement.lean}, lines 159--169 of the \\href{https://www.math.ias.edu/~bhatt/resolutions/index.html}{Lean development}.

*Version*  
Resolution of singularities · earlier draft, 12 December 2026

**Reading or claim**

~~~~text
Can one require only that the new stable family agree on the old sharp field and that every tested formal extension fix \(v\)? Without requiring the family itself to fix \(v\), integrality of the scaled coefficients and the unit alternative below the cap do not follow.
~~~~

**Correction or proposal**

~~~~text
Require the stable family itself to fix every \(v_i\), as the formal predicate already does at line 165. State explicitly that \(v\) is Gauss over \(K(a)\). The canonical Gauss extension then realizes the family. Every other tested formal extension has identical field coefficients. The successor argument supplies both hypotheses by the chart output and joint Gauss data, so the repaired proposition and its application stand.
~~~~

**Evidence**

~~~~text
Over \(k=\mathbf F_p\) take jointly Gauss \(X,H,T,D,W,a\), the first four of multiplicatively independent norms in \((0,1)\), \(|HD|<|X|\), the last two of norm one. Put \(v=XHTD,\ z=Hv,\ y=X^2T+v,\ x=zW,\ K=k(X,z,x,y)\). The monomials \(X,z,X^2T,v\) are a unimodular change, and \(|v|<|X^2T|\), so \(X,z,x,y,v,a\) are jointly Gauss. In particular \(v\) is Gauss over \(K(a)\). Fullness follows by separating exponent classes modulo \(p\) after clearing a common \(p\)-power denominator. On the center of \(B_0=k[X,z,x,y]\) take the additive formal flow \(x,y\mapsto x+U,y+U\), fixing \(X,z\), with \(|z|<c_A<1\). It preserves the center coefficientwise by formal inversion at units. The Gauss bound at \(|z|=|x|<|y|\) and witness \(x,\tau_1 x=1\) give radius \(|z|\). Use the chart \(R=k[X,H,T,D,W]_{(X,H,T,D)}\) with these four boundary entries and residue coordinate \(W\). Their independent weights and the Gauss residue \(W\) give rational rank four and full residue field \(k(W)\). Both \(v,z\) are adapted and \(x\) is monomial. The expressions \(H=z/v,\ T=(y-v)/X^2,\ D=Xv^2/(z(y-v)),\ W=x/z\) give monomial denominators over \(B_0[v]\), since \(y-v=X^2T\). Clearing numerator and unit denominator by the same monomial handles every element of \(R\). For any model \(B\) with the same center, clear the finitely many old coefficients in these expressions by one norm-one element of \(B\), retaining monomial denominators. Translate \(x,y,v\) simultaneously by \(za\), fixing \(X,z,a\). Both signs are isometric by the Gauss formula. Extend globally and use this same map for both families. It preserves both rational fields with parameter and hence both sharp fields, realizing the old convergent series. It fixes \(X,T\), sends \(H\) to \(H/(1+Ha)\), \(D\) to \(D(1+Ha)^2\), and \(W\) to \(W+a\). Both signs preserve the center of \(R[a]\), hence its local henselization, with unit boundary ratios. Yet the formal extension fixing \(v\) has \(z\tau'_1(T)=z/X^2=H^2TD/X\notin R\), since its numerator is nonzero modulo \(X\).
~~~~

**Scope**  
Used in the resolution argument · prop:outer-tight-ring

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.3 Astra at reasoning effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FR1
