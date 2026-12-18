# Algorithms for Modular Elliptic Curves, second edition

John E. Cremona

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## S6-IE10

**Documented** · remark: Negation and the constant kernel polynomial

\\S3.1, p. 63; \\S2.13, p. 44

*Version*  
Cambridge University Press, Cambridge, 1997; Author-hosted corrected text: Chapter II, \\S2.8, p. 29, and \\S2.13, pp. 42–44; Chapter III, \\S3.2, pp. 65–68, and \\S3.6, Method 1, pp. 84–86; https://johncremona.github.io/book/fulltext/chapter2.pdf; https://johncremona.github.io/book/fulltext/chapter3.pdf

**Reading or claim**

~~~~text
Two displayed conventions in the author-hosted text of Cremona1997 need the following corrections. On p.~63 the point map described as negation is printed $(x,y)\mapsto(x,y-a_1x-a_3)$. It is $(x,y)\mapsto(x,-y-a_1x-a_3)$, as follows either from the two roots of the quadratic equation in $y$, or from the stated transformation $T(0,-a_1,-a_3,-1)$. For example, on $y^2=x^3-2$ the point $(3,5)$ has negative $(3,-5)$; the printed formula would fix it. On p.~44 the kernel-polynomial recurrence is given with $P_0(t)=0$. Its constant must be $P_0(t)=1$: $G_0(x)=e^{-x}$ has constant term one, and the same paragraph gives $P_1(t)=t-\gamma$ and $P_1'=P_0$. The displayed $G_1,G_2$ expressions used in statements of the paper already have the correct constants, and the coordinate formulas used for the conductor table are unchanged. Both original pages and both elementary corrections were checked independently by two model readers, both using GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Scope**  
Printed as remark C.10 on p. 391 of Paper I (v5).

**Attribution**  
Check events recorded for this note: connected-argument first reading in an earlier checkpoint of the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 13 December 2026); used and rechecked in the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 14 December 2026).

[Source](../../SOURCES.md#src-12e99fab130e68) · IE10 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/I/v5/S6_series_I.pdf)
