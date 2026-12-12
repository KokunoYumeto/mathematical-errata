# Groebner Basis Under Composition I

Hoon Hong

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## RES-HH1

**Documented** · misprint

Page~645, paragraph following Theorem~2.1, compared with condition (B)(b) there and Notation/Definitions~2.1 on pp.~644--645.

*Version*  
Journal of Symbolic Computation 25 (1998), pp.~643--662

**Reading or claim**

~~~~text
The prose following the criterion says the usual bound uses \(\operatorname{lt}(S(g_i,g_j))\) in place of \(\operatorname{lcm}(\operatorname{lt}(h_k)\operatorname{lt}(g_k))\).
~~~~

**Correction or proposal**

~~~~text
In the explanatory paragraph use \(\operatorname{lcm}(\operatorname{lt}(g_i),\operatorname{lt}(g_j))\), as already printed correctly in Theorem~2.1(B)(b). The criterion and its application to the relatively prime pure powers stand.
~~~~

**Evidence**

~~~~text
The displayed least common multiple in that prose has only one argument, the product on the left of (B)(b). Even interpreting the least common multiple of one term as that term would make the printed strict criterion read \(m<m\). For instance take \(g_1=x^2+1,\ g_2=y^2\). Then \(S(g_1,g_2)=y^2=1\cdot g_2\), and the strict bound to test is \(y^2<x^2y^2\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-generic-words

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · HH1
