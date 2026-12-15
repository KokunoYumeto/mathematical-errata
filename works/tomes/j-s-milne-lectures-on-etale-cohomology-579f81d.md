# J. S. Milne, Lectures on Etale Cohomology

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T5-BV-SF-0095

**Documented** · Tate twist in the degree-zero source does not match the canonical purity arrow to the displayed supported target.

Printed p.139, first degree-zero coefficient in the displayed chain defining the class of a singular prime cycle. PDF index138. Compare correct smooth-cycle formula and Lemma23.1 on printed138/index137, Theorem16.1 on108/index107, and Theorem16.7 with its spectral-sequence consequence on111-112/indices110-111.

*Version*  
Version 2.21, March 22, 2013; official PDF, 1514442 bytes, SHA256 ac4f122f371d38a44c58c296b7dbf88081d89d2de2334070bff3606771c01077

**Reading or claim**

~~~~text
The chain starts Lambda ~= H^0(Z\Y,Lambda(c)) ~= H_{Z\Y}^{2c}(X\Y,Lambda(c)) ~= H_Z^{2c}(X,Lambda(c)) -> H^{2c}(X,Lambda(c)).
~~~~

**Correction or proposal**

~~~~text
Use Lambda -> H^0(Zsmooth,Lambda) -> H_{Zsmooth}^{2c}(X\Y,Lambda(c)) -> H_Z^{2c}(X,Lambda(c)) -> H^{2c}(X,Lambda(c)). The third arrow is inverse restriction; semi-purity kills H_Y^{2c} and H_Y^{2c+1}, proving unique extension and both inverse composites. For a chosen basis tau, j_tau(a tau)=a and h_tau(a)=a tau are inverse between the actual section modules. With kappa the constant-section map, (pur j_tau)h_tau kappa=pur kappa. Under tau'=u tau the adjacent factors u^-1 and u cancel. Derived Ri! is distinguished from the source's underived i!.
~~~~

**Evidence**

~~~~text
Purity gives H^{r-2c}(Z,Lambda(b-c)) ~= H_Z^r(X,Lambda(b)); at r=2c,b=c its source is untwisted H^0. For the Q-defined pair (A^1,{0}) base-changed to Qbar with c=1,Lambda=F3, conjugation acts by -1 on H^0(Lambda(1)) and by +1 on H_Z^2(Lambda(1)). Equivariance forces 2T(v)=0, hence T=0; the canonical untwisted orientation is nonzero. This is a failure of equivariance for that middle arrow, not a denial of chosen linear identifications.
~~~~

**Scope**  
What still holds: The untwisted smooth-cycle formula on138, semi-purity23.1, smooth-pair purity16.1/16.7, and the total canonical cycle map are retained. The whole printed chain also has the explicit coordinated chosen-basis reading whose factors cancel. No claim is made against these valid constructions or against an arbitrary non-equivariant linear isomorphism.

**Attribution**  
GPT-6 Astra (OpenAI), ChatGPT Pro mode; the run; the run. This is post-disclosure targeted verification, not independent discovery or statement-only reconstruction. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0095

## T5-BV-SF-0096

**Documented** · Unbound degree letter in the proper Gysin target; the dimension difference e determines the shift.

Printed p.145, Gysin map subsection, after a=dim X,d=dim Y,e=d-a and the compactly supported pullback display; target degree r-2c. PDF index144. The duality input is Theorem24.1 on printed144/index143; Remark24.2 on145 gives the defining trace equation and closed-immersion/composition cases.

*Version*  
Version 2.21, March 22, 2013; official PDF, 1514442 bytes, SHA256 ac4f122f371d38a44c58c296b7dbf88081d89d2de2334070bff3606771c01077

**Reading or claim**

~~~~text
For proper pi:Y->X with a=dim X,d=dim Y,e=d-a, the displayed target is pi_*:H^r(Y,Lambda)->H^{r-2c}(X,Lambda(-e)); c is not defined in that construction.
~~~~

**Correction or proposal**

~~~~text
Use pi_*:H^r(Y,Lambda(t))->H^{r-2e}(X,Lambda(t-e)), e=d-a, defined by inverse duality applied to the displayed functional. Properness preserves compact supports under pullback. Both degree and twist sums equal the trace domain. The adjoint characterization proves uniqueness and composition. For a codimension c closed immersion, e=-c and the shift is +2c,+c; at r=t=0 the result equals the cycle class by purity/trace normalization and perfectness.
~~~~

**Evidence**

~~~~text
The functional x -> Tr_Y(y cup pi^*x) is on H_c^{2d-r}(X,Lambda(d-t)). Duality on X requires 2a-q=2d-r and a-b=d-t, hence q=r-2e,b=t-e. For a point immersion in P^1, e=-1, and 1 maps to its nonzero degree2/twist1 class of trace1. Reading c as positive codimension would instead place it in H^-2=0.
~~~~

**Scope**  
What still holds: The proper smooth separated scope, Theorem24.1, the native twist -e, the defining trace equation, closed-immersion specialization and composition are retained. Only the undefined degree letter is repaired. The identity map and equal-dimensional finite maps preserve degree/twist, and P^1 structure pushforward sends the point class to1.

**Attribution**  
GPT-6 Astra (OpenAI), ChatGPT Pro mode; the run; the run. This is post-disclosure targeted verification, not independent discovery or statement-only reconstruction. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0096
