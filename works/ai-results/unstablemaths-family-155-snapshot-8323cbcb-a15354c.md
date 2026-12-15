# UnstableMaths, family 155, snapshot 8323cbcb

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## AIR-f155-products

**Documented** · Strict bound at equality

Improvement 5, readme lines 486, 537–539 and 551

*Version*  
UnstableMaths, family 155, snapshot 8323cbcb

**Reading or claim**

~~~~text
The round fourteen constructions have sizes strictly below \(V\cdot10303L\) for \(V=24,36\).
~~~~

**Correction or proposal**

~~~~text
Use equality for these choices and short decimal approximations. The weaker bounds \(6.89\cdot10^{81}\) and \(1.04\cdot10^{82}\) hold for the respective products.
~~~~

**Evidence**

~~~~text
The specified \(|H_0|=L\) and \(q=10303\) give exactly \(VqL\) by line 486. For \(V=36\) the result exceeds \(1.0323\cdot10^{82}\).
~~~~

**Attribution**  
Check recorded: 256 and 330 independently compared these choices. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f155:products

## AIR-f155-rounding

**Documented** · Decimal precision

Improvement 5, readme lines 559, 562 and 648

*Version*  
UnstableMaths, family 155, snapshot 8323cbcb

**Reading or claim**

~~~~text
The two products using \(5779\) and the ratio \(10303/5779\) appear as short decimals.
~~~~

**Correction or proposal**

~~~~text
Use approximate equalities or the exact expressions in the same lines. This has no effect on the integer bounds.
~~~~

**Evidence**

~~~~text
For \(V=20,24\), the fractions \(V\cdot5779L/10^{81}\) strictly exceed \(3.217\) and \(3.860\), respectively. Also \(1.78<10303/5779<1.783\).
~~~~

**Attribution**  
Check recorded: 256 checked by multiplying the specified primes. 330 also recalculated both products and the ratio. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f155:rounding

## AIR-f155-coprime

**Documented** · Missing condition

Readme line 640

*Version*  
UnstableMaths, family 155, snapshot 8323cbcb

**Reading or claim**

~~~~text
The affine order \(r^2-1\) is always divisible by six.
~~~~

**Correction or proposal**

~~~~text
The divisibility holds precisely when \(\gcd(r,6)=1\), by reduction modulo two and three. It holds for the large primes in the numerical comparison.
~~~~

**Evidence**

~~~~text
The prime power \(r=4\) gives \(15\).
~~~~

**Attribution**  
Check recorded: 256 and 330 checked both implications and the counterexample. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f155:coprime

## AIR-f155-nonunits

**Documented** · Counting slip

Readme lines 266, 273 and 612

*Version*  
UnstableMaths, family 155, snapshot 8323cbcb

**Reading or claim**

~~~~text
The summary speaks of two nonunit pairs in the base cases at \(5\) and \(7\).
~~~~

**Correction or proposal**

~~~~text
Use four at \(5\) and two at \(7\), as in the detailed arguments.
~~~~

**Evidence**

~~~~text
The indices \(0,\ldots,8\) give \(9-r\) pairs with nonzero distance divisible by \(r\) when \(r=5,7\).
~~~~

**Attribution**  
Check recorded: 330 flagged the summary and 256 independently enumerated the pairs. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f155:nonunits

## AIR-f155-exception

**Documented** · Missing exception

Readme lines 552 and 638

*Version*  
UnstableMaths, family 155, snapshot 8323cbcb

**Reading or claim**

~~~~text
Counting forces \(q\ge s(s+2)\) for a partition into \(s\) difference bases.
~~~~

**Correction or proposal**

~~~~text
Keep the possible \(q=s(s+1)+1\) for odd \(q\) as in line 552. Its exclusion for \(s=75\) uses a separate argument in the notes.
~~~~

**Evidence**

~~~~text
At \(s=2,q=7\) the set \(\{0,1,3\}\) realizes each difference. The complement meets each of its translates since \(4+4>7\).
~~~~

**Attribution**  
Check recorded: 256 and 330 checked the two sets and the earlier statement. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f155:exception
