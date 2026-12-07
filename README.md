# A counterexample to the Kaprekar regular-cycle conjecture

A regular period-three cycle in base 13 disproves the conjectured extension of Theorem 13 in Kay and Downes-Ward (2022). Each of its three members violates the inequality condition in Definition 5.

## Source and claim

Anthony Kay and Katrina Downes-Ward, *Fixed Points and Cycles of the Kaprekar Transformation: 1. Odd Bases*, Journal of Integer Sequences **25** (2022), Article 22.6.7.

[Original paper (PDF)](https://cs.uwaterloo.ca/journals/JIS/VOL25/Kay/kay5.pdf#page=18)

The paragraph following Theorem 14 (p. 18) conjectures that the regular-cycle inequality of Theorem 13 holds in every base $b\equiv 1\pmod 4$. In the notation of Definition 5, equation (15) (p. 12), if $k_i$ counts occurrences of digit $i$ and $B=b-1$, the conjecture requires

$$\sum_{i=0}^{p}k_i\ne\sum_{i=q}^{B}k_i\qquad(0\le p<q\le B)$$

for every member of a regular cycle. Regularity requires every digit to occur and $k_B>k_0$.

## Explicit counterexample

Take $b=13$, so $b\equiv1\pmod4$. Write `A`, `B` and `C` for digits 10, 11 and 12. Define three 29-digit base-13 integers:

```text
N1 = CBA9888765320CCCBA97654443211
N2 = CBBA9876553320CBA997765432111
N3 = CBAA9876653220CBAA97665432211
```

For a fixed digit count, the Kaprekar transformation $T$ subtracts the integer formed by sorting digits in ascending order from the integer formed by sorting them in descending order. The following exact base-13 subtractions demonstrate the cycle:

```text
T(N1) = N2
  CCCCBBAA998887766554443322110
- 011223344455667788899AABBCCCC
  -----------------------------
  CBBA9876553320CBA997765432111

T(N2) = N3
  CCBBBAA9998777665554333221110
- 0111223334555667778999AABBBCC
  -----------------------------
  CBAA9876653220CBAA97665432211

T(N3) = N1
  CCBBAAAA998776666554332222110
- 011222233455666677899AAAABBCC
  -----------------------------
  CBA9888765320CCCBA97654443211

```

Thus $T(N_1)=N_2$, $T(N_2)=N_3$ and $T(N_3)=N_1$. The three integers are distinct, so their period is exactly three.

## Digit counts and violation

| Member | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | A | B | C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| N1 | 1 | 2 | 2 | 2 | 3 | 2 | 2 | 2 | 3 | 2 | 2 | 2 | 4 |
| N2 | 1 | 3 | 2 | 3 | 1 | 3 | 2 | 3 | 1 | 3 | 2 | 3 | 2 |
| N3 | 1 | 2 | 4 | 2 | 1 | 2 | 4 | 2 | 1 | 2 | 4 | 2 | 2 |

Every count is positive. All three members have exactly one zero and more than one `C`, so the cycle is regular.

Choose the permitted cutoffs $p=4$, $q=9$. The sums are:

| Member | $k_0+\cdots+k_4$ | $k_9+k_{10}+k_{11}+k_{12}$ |
|---|---:|---:|
| N1 | 10 | 10 |
| N2 | 10 | 10 |
| N3 | 10 | 10 |

In particular, for N1 the equality reads $1+2+2+2+3=2+2+2+4=10$. Hence equation (15) fails for a regular cycle in a base congruent to 1 modulo 4. This disproves the conjectured extension of Theorem 13. In addition, N2 and N3 each have just one occurrence of digits 4 and 8, contradicting the conjectured lower bound of two occurrences of each nonzero digit.

## Reproduce the checks

Requires Python 3; no third-party packages are needed.

```sh
python verify.py
```

The script loads the explicit cycle in `cycle.json`, independently performs the three subtractions using arbitrary-precision integers, checks regularity and period, and verifies the two equal digit-count sums for every member.

## Files

- `README.md` — statement, counterexample and proof.
- `cycle.json` — explicit digit strings, counts and cutoffs.
- `verify.py` — exact-arithmetic verifier.
- `LICENSE` — MIT license for the repository materials.

## Scope

Documented 7 December 2026. No claim of minimality or publication priority is made. The base-5 theorem itself is unaffected; only the conjectured generalization is disproved here. The separate fixed-point conjecture following Theorem 14 is outside the scope of this repository.
