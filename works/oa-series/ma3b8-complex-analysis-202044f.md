# MA3B8: Complex Analysis

Peter M. Topping

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA7-C7-2266-01

**Documented** · local sign errors in a scalar geometric expansion

Section8.6, equation(8.6.6) in the full Laurent-theorem proof, p.84.

*Version*  
Topping, P. M. (2024, July29 version). MA3B8: Complex Analysis. University of Warwick, Autumn2023 lecture notes. · 29 July2024 version · University of Warwick, Autumn2023 lecture notes · https://warwick.ac.uk/fac/sci/maths/people/staff/peter\_topping/teaching/ma3b8\_cplxanal\_24\_07\_29.pdf

**Reading or claim**

~~~~text
For \(|w|<|z|\), the source writes \((w-z)^{-1}=z^{-1}(1-w/z)^{-1}=z^{-1}\sum_{k\ge0}(w/z)^k\). Both expressions on the right need a minus sign.
~~~~

**Correction or proposal**

~~~~text
Use \((w-z)^{-1}=-z^{-1}(1-w/z)^{-1}=-z^{-1}\sum_{k\ge0}(w/z)^k\). The immediately following(8.6.7) already uses the corrected sign: the minus sign on the inner contour integral cancels this one, yielding the correct negative-index Laurent coefficients.
~~~~

**Evidence**

~~~~text
Take \(w=1\), \(z=2\), which satisfies the strict radius condition. The left side is \(-1\), while each printed expression on the right is \(1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2266-01
