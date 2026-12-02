<div align="center">
<p class="smol-heading"> SECURITY IN COMPUTING: MODULE 1 </p>
<p class="big-heading"><b>Basics of Number Theory and Security</b></p>
</div>

---

## Divisibility and the Division Algorithm

An integer \\(d\\) divides an integer \\(a\\) when \\(a=dk\\) for some integer \\(k\\). We write \\(d\mid a\\). If \\(d\nmid a\\), no such integer quotient exists.

The division algorithm says that dividing any integer \\(a\\) by a positive integer \\(d\\) gives a unique quotient \\(q\\) and remainder \\(r\\), where the remainder is between zero and \\(d-1\\).

<div class="formulabox">

\\[a=dq+r,\qquad 0\le r<d\\]

</div>

For example, dividing \\(23\\) by \\(5\\) gives quotient \\(4\\) and remainder \\(3\\): \\(23=5(4)+3\\).

For positive \\(a\\) and \\(d\\), integer division computes the quotient and remainder directly:

```py
Divide(a, d):
  q = floor(a / d)
  r = a - d * q
  return (q, r)
```

<div class="questionbox">

**Question.** Write \\( -17\\) in the form \\(7q+r\\), with \\(0\le r<7\\).

**Solution.** Since \\(-17=7(-3)+4\\), the quotient is \\(q=-3\\) and the remainder is \\(r=4\\).

</div>

## Euclidean Algorithm

The greatest common divisor (GCD) of two integers is their largest positive common divisor. The Euclidean algorithm finds it by repeatedly replacing a pair with the divisor and remainder. The GCD does not change at each step.

<div class="formulabox">

\\[\gcd(a,b)=\gcd(b, a\bmod b)\\]

</div>

The process follows this chain until the remainder is zero; the last nonzero remainder is the GCD:

```py
(a, b) → (b, r₁) → (r₁, r₂) → … → (gcd, 0)
```

```py
Euclid(a, b):
  while b != 0:
    (a, b) = (b, a mod b)
  return a
```

<div class="questionbox">

**Question.** Find \\(\gcd(294,756)\\).

**Solution.**

\\[756=2(294)+168,\quad 294=1(168)+126\\]
\\[168=1(126)+42,\quad 126=3(42)+0\\]

The last nonzero remainder is \\(42\\), so \\(\gcd(294,756)=42\\).

</div>

## Extended Euclidean Algorithm

The extended Euclidean algorithm does more than find the GCD: it also finds integers \\(x\\) and \\(y\\) such that \\(ax+by=\gcd(a,b)\\). It first applies the Euclidean algorithm, then works backward through the remainder equations to express the GCD as a combination of the original numbers. When the GCD is \\(1\\), the coefficient of \\(a\\) gives the inverse of \\(a\\) modulo \\(b\\).

<div class="formulabox">

\\[ax+by=\gcd(a,b)\\]

If \\(\gcd(a,n)=1\\), then \\(ax\equiv1\pmod n\\), so \\(x\\) is the inverse of \\(a\\) modulo \\(n\\).

</div>

The iterative version tracks the coefficients of both inputs as the remainders are updated:

```py
ExtendedEuclid(a, b):
  old_r = a; r = b
  old_x = 1; x = 0
  old_y = 0; y = 1
  while r != 0:
    q = old_r div r
    (old_r, r) = (r, old_r - q * r)
    (old_x, x) = (x, old_x - q * x)
    (old_y, y) = (y, old_y - q * y)
  return (old_r, old_x, old_y)  // gcd, x, y
```

<div class="questionbox">

**Question.** Find the inverse of \\(26\\) modulo \\(7\\) using the extended Euclidean algorithm.

**Solution.** Apply Euclid, then substitute backward:

\\[26=3(7)+5,\qquad 7=1(5)+2,\qquad 5=2(2)+1\\]
\\[1=5-2(2)=5-2(7-5)=3(5)-2(7)\\]
\\[1=3(26-3(7))-2(7)=3(26)-11(7)\\]

Thus \\(3(26)\equiv1\pmod7\\), so the inverse is \\(3\\).

</div>

### Table Method of Solving

Start with the larger number in \\(A_3\\) and the smaller number in \\(B_3\\). The columns \\(A_1,A_2\\) record how \\(A_3\\) is made from the two starting numbers; \\(B_1,B_2\\) do the same for \\(B_3\\):

\\[A_3=A_1a+A_2b,\qquad B_3=B_1a+B_2b\\]

For each row, divide \\(A_3\\) by \\(B_3\\) and put the quotient in \\(Q\\). The next row moves the old \\(B\\) values into \\(A\\), then calculates the new \\(B\\) values by subtracting \\(Q\\) times the old \\(B\\) values from the old \\(A\\) values. This applies the same subtraction to the numbers and to their coefficients. Repeat until \\(B_3=0\\); the last nonzero value of \\(A_3\\) is the GCD.

<div class="questionbox">
<!-- Preserve during rewrites -->

**Question:** \\(\text{GCD}(30, 18)\\)

| \\(Q\\) | \\(A_1\\) | \\(A_2\\) | \\(A_3\\) | \\(B_1\\) | \\(B_2\\) | \\(B_3\\) |
| ------- | --------- | --------- | --------- | --------- | --------- | --------- |
| \\(-\\) | \\(1\\)   | \\(0\\)   | \\(30\\)  | \\(0\\)   | \\(1\\)   | \\(18\\)  |
| \\(1\\) | \\(0\\)   | \\(1\\)   | \\(18\\)  | \\(1\\)   | \\(-1\\)  | \\(12\\)  |
| \\(1\\) | \\(1\\)   | \\(-1\\)  | \\(12\\)  | \\(-1\\)  | \\(2\\)   | \\(6\\)   |
| \\(2\\) | \\(-1\\)  | \\(2\\)   | \\(6\\)   | \\(3\\)   | \\(-5\\)  | \\(0\\)   |

**The final answer is \\(\text{GCD}(6, 0)\\) which is \\(6\\).**

</div>
<div class="questionbox">

**Question:** \\(\text{GCD}(294, 756)\\)

| \\(Q\\) | \\(A_1\\) | \\(A_2\\) | \\(A_3\\) | \\(B_1\\) | \\(B_2\\) | \\(B_3\\) |
| ------- | --------- | --------- | --------- | --------- | --------- | --------- |
| \\(-\\) | \\(1\\)   | \\(0\\)   | \\(756\\) | \\(0\\)   | \\(1\\)   | \\(294\\) |
| \\(2\\) | \\(0\\)   | \\(1\\)   | \\(294\\) | \\(1\\)   | \\(-2\\)  | \\(168\\) |
| \\(1\\) | \\(1\\)   | \\(-2\\)  | \\(168\\) | \\(-1\\)  | \\(3\\)   | \\(126\\) |
| \\(1\\) | \\(-1\\)  | \\(3\\)   | \\(126\\) | \\(2\\)   | \\(-5\\)  | \\(42\\)  |
| \\(3\\) | \\(2\\)   | \\(-5\\)  | \\(42\\)  | \\(-7\\)  | \\(18\\)  | \\(0\\)   |

**The final answer is \\(\text{GCD}(42, 0)\\) which is \\(42\\).**

</div>

## Modular Arithmetic

Two integers are congruent modulo \\(n\\) when they have the same remainder after division by \\(n\\). Equivalently, their difference is divisible by \\(n\\). We usually choose a remainder from \\(0\\) to \\(n-1\\).

<div class="formulabox">

\\[a\equiv b\pmod n\quad\Longleftrightarrow\quad n\mid(a-b)\\]

\\[(a+b)\bmod n=((a\bmod n)+(b\bmod n))\bmod n\\]
\\[(ab)\bmod n=((a\bmod n)(b\bmod n))\bmod n\\]

</div>

These rules let us reduce numbers during a calculation rather than waiting until the end.

Repeated squaring computes powers modulo \\(n\\) efficiently, using only logarithmically many multiplications:

```py
ModularPower(a, e, n):
  result = 1
  a = a mod n
  while e > 0:
    if e is odd:
      result = (result * a) mod n
    a = (a * a) mod n
    e = floor(e / 2)
  return result
```

<div class="questionbox">

**Question.** Find \\((38+29)\bmod 7\\).

**Solution.** Reduce first: \\(38\equiv3\pmod7\\) and \\(29\equiv1\pmod7\\). Thus \\(38+29\equiv3+1=4\pmod7\\).

</div>

## Prime Numbers

A prime is an integer greater than \\(1\\) whose only positive divisors are \\(1\\) and itself. A composite integer greater than \\(1\\) has other positive divisors. The number \\(1\\) is neither prime nor composite.

Every integer greater than \\(1\\) has a unique factorization into primes, apart from the order of the factors.

<div class="formulabox">

\\[84=2^2\cdot3\cdot7\\]

</div>

<div class="questionbox">

**Question.** Is \\(91\\) prime?

**Solution.** No. Since \\(91=7\cdot13\\), it has divisors other than \\(1\\) and itself, so it is composite.

</div>

## Fermat’s Little Theorem

Fermat’s Little Theorem simplifies powers modulo a prime. If \\(p\\) is prime and \\(p\nmid a\\), then raising \\(a\\) to the power \\(p-1\\) gives remainder \\(1\\) modulo \\(p\\).

<div class="formulabox">

\\[a^{p-1}\equiv1\pmod p\quad\text{when }p\text{ is prime and }p\nmid a\\]

</div>

<div class="questionbox">

**Question.** Find \\(3^{100}\bmod7\\).

**Solution.** Since \\(7\\) is prime and does not divide \\(3\\), Fermat’s theorem gives \\(3^6\equiv1\pmod7\\). As \\(100=6(16)+4\\),

\\[3^{100}\equiv(3^6)^{16}3^4\equiv3^4=81\equiv4\pmod7\\]

</div>

## Euler’s Theorem

Euler’s theorem extends Fermat’s theorem to any positive modulus. The totient \\(\varphi(n)\\) counts the positive integers up to \\(n\\) that are relatively prime to \\(n\\). If \\(\gcd(a,n)=1\\), then \\(a\\) raised to this count is congruent to \\(1\\) modulo \\(n\\).

<div class="formulabox">

\\[a^{\varphi(n)}\equiv1\pmod n\quad\text{when }\gcd(a,n)=1\\]

For distinct primes \\(p,q\\): \\(\varphi(pq)=(p-1)(q-1)\\).

</div>

<div class="questionbox">

**Question.** Find \\(3^{20}\bmod10\\).

**Solution.** \\(\varphi(10)=4\\), and \\(\gcd(3,10)=1\\), so \\(3^4\equiv1\pmod{10}\\). Therefore \\(3^{20}=(3^4)^5\equiv1\pmod{10}\\).

</div>

## Testing for Primality

To test whether \\(n>1\\) is prime, it is enough to check whether any prime up to \\(\sqrt n\\) divides it. If none does, \\(n\\) is prime. This works because any composite number has a factor no larger than its square root.

<div class="formulabox">

If \\(n\\) is composite, then \\(n=ab\\) for some \\(a\le\sqrt n\\) and \\(b\le\sqrt n\\).

</div>

```python
IsPrime(n):
  if n < 2: return false
  d = 2
  while d * d <= n:
    if n mod d == 0: return false
    d = d + 1
  return true
```

<div class="questionbox">

**Question.** Is \\(97\\) prime?

**Solution.** \\(\sqrt{97}<10\\), so test the primes \\(2,3,5,7\\). The number is divisible by none of them; therefore \\(97\\) is prime.

</div>

## Chinese Remainder Theorem

The Chinese Remainder Theorem combines congruences with pairwise coprime moduli. There is exactly one solution modulo the product of the moduli. In practice, find a number that satisfies all the congruences, then reduce it modulo that product.

<div class="formulabox">

If \\(\gcd(m_i,m_j)=1\\) for \\(i\ne j\\), then the system \\(x\equiv a_i\pmod{m_i}\\) has one solution modulo \\(M=\prod_i m_i\\).

</div>

For small moduli, a simple search can find the solution. More efficient CRT algorithms use modular inverses.

```py
FindCRT(a, m, b, n):
  x = a
  while x mod n != b:
    x = x + m
  return x mod (m * n)
```

<div class="questionbox">

**Question.** Solve \\(x\equiv2\pmod3\\) and \\(x\equiv3\pmod5\\).

**Solution.** Numbers congruent to \\(2\\) modulo \\(3\\) are \\(2,5,8,11,\ldots\\). The first that is \\(3\\) modulo \\(5\\) is \\(8\\). Thus \\(x\equiv8\pmod{15}\\).

</div>

## Wilson’s Theorem

Wilson’s theorem characterizes primes using factorials. A factorial \\(k!\\) is the product of all positive integers up to \\(k\\). The theorem is mainly useful for theoretical results and small examples, since factorials become large quickly.

<div class="formulabox">

\\[p\text{ is prime}\quad\Longleftrightarrow\quad(p-1)!\equiv-1\pmod p\\]

</div>

<div class="questionbox">

**Question.** Use Wilson’s theorem to verify that \\(5\\) is prime.

**Solution.** \\((5-1)!=4!=24\equiv4\equiv-1\pmod5\\). Therefore Wilson’s condition holds, and \\(5\\) is prime.

</div>

## Discrete Logarithms

A discrete logarithm reverses modular exponentiation. Given a base \\(g\\), a modulus \\(p\\), and a result \\(y\\), find an exponent \\(x\\) such that \\(g^x\equiv y\pmod p\\). For suitable large parameters, this problem is computationally difficult and is used in public-key cryptography.

<div class="formulabox">

\\[\log_g y\pmod p=x\quad\text{means}\quad g^x\equiv y\pmod p\\]

</div>

For small examples, test successive powers until the target remainder appears:

```py
DiscreteLogBruteForce(g, y, p):
  value = 1
  for x = 0, 1, 2, ...:
    if value == y: return x
    value = (value * g) mod p
  return no_solution
```

<div class="questionbox">

**Question.** Find \\(x\\) such that \\(2^x\equiv3\pmod5\\).

**Solution.** The powers of \\(2\\) modulo \\(5\\) are \\(2^1\equiv2\\), \\(2^2\equiv4\\), \\(2^3\equiv3\\). Therefore \\(x=3\\) is a solution.

</div>
