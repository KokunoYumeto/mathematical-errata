# Bruce Hughes, Stratified path spaces and fibrations

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## T5-BV-SF-0007

**Documented** · literal output formula fails continuity

Auxiliary Lemma 8.1 and Addendum 8.2, author pp.16--18

*Version*  
1999 author PDF StratifedPathSpaces\_NO\_DIAGRAMS.pdf; published formula pp.367--369

**Reading or claim**

~~~~text
Continuity of \(\widehat h(z,s)(t)=\widetilde h(z,s(1-t))(su(z,1-t)+(1-s)t)\) for \(z\notin A,t>0\), with branch \(h(z,s(1-t))\) on \(A\) or at \(t=0\), under the displayed premises.
~~~~

**Correction or proposal**

~~~~text
The complete metric path-extension construction, with relative positive selector, endpoint identities and missing-corner estimates, is printed as the metric Limbo repair.
~~~~

**Evidence**

~~~~text
Take \(X=\mathbb R,Z=[0,1],A=\{0\},f=h=0\), and \(\widetilde h(z,s)(t)=st/z\). Every premise holds, but \(\widehat h(z,1/2)(1/2)=u(z,1/2)/(8z)+1/(16z)\ge1/(16z)\), whereas the branch at \(z=0\) is zero. Truncating to \(\min\{1,st/z\}\) supplies the compact-target check.
~~~~

**Scope**  
What still holds: A full lift exists even in the counterexample. The whole-stratum tameness theorem is retained through the separate repaired construction; the formula counterexample does not refute that theorem.

**Attribution**  
Hughes's complete author-version reading belongs to the named historical source checker. The post-reset report reconstructs an earlier review; it is not a new independent execution. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0007

## T5-BV-SF-0009

**Documented** · displayed branch lies outside its target

Lemma 8.3, author p.19

*Version*  
1999 author PDF

**Reading or claim**

~~~~text
The target adjoins only constant paths \(L'\), but the branch over \(A=f^{-1}(L')\) is \(t\mapsto F(z,s(1-t))\).
~~~~

**Correction or proposal**

~~~~text
The full-time variant of the metric repair gives the required constant-path branch and its continuity/endpoint identities.
~~~~

**Evidence**

~~~~text
For \(X=L=\mathbb R,K=\varnothing\), one-point parameter space, \(f=0\), and \(F(s)=s\), the map \(q':L'\to L\) is a homeomorphism but the printed output \(t\mapsto s(1-t)\) is nonconstant for \(s>0\).
~~~~

**Scope**  
What still holds: The recorded repaired lifting construction supplies the stated later uses; no complete-paper rejection is made.

**Attribution**  
Hughes's complete author-version reading belongs to the named historical source checker. The post-reset report reconstructs an earlier review; it is not a new independent execution. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0009

## T5-BV-SF-0008

**Documented** · impossible strict diameter requirement at the endpoint

proof of Auxiliary Lemma 8.1, author pp.16--18 / published pp.367--369

*Version*  
1999 author PDF; exact author and journal locators retained

**Reading or claim**

~~~~text
Select positive \(N\) with \(\operatorname{diam}\widetilde h(z,t)([0,N(z,t)])<2\operatorname{diam}f(z)([0,t])\) and \(N(z,0)=1\).
~~~~

**Correction or proposal**

~~~~text
The metric repair uses an explicitly positive admissible-prefix bound and relative modification. Changing this inequality alone does not repair the separate failed output formula.
~~~~

**Evidence**

~~~~text
At \(t=0\), the right side is zero and the left side is nonnegative. For the zero initial paths in the printed counterexample, the right side is zero for every \(t\).
~~~~

**Scope**  
What still holds: The repaired metric lifting input and subsequent whole-stratum proof retain their own complete arguments.

**Attribution**  
Hughes's complete author-version reading belongs to the named historical source checker. The post-reset report reconstructs an earlier review; it is not a new independent execution. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0008
