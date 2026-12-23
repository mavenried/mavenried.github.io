<div align="center">
<p class="smol-heading"> SECURITY IN COMPUTING: MODULE 1 </p>
<p class="big-heading"><b>Verbatim Transcription of Handwritten Notes</b></p>
</div>

---

> Transcribed in the order of the three PDFs in `~/Downloads`. Wording, notation, examples, and answer values follow the handwriting, including apparent mistakes. Crossed-out text and illegible marks are omitted. Tables are represented as Markdown tables; handwritten diagrams are represented in Mermaid where useful.

## Module 1 notes — part 1 (13 pages)

### Page 1 — GCD

**Module - 1.**

**Basics of Number theory and Security**

**GCD (Greatest Common Divisor)**

GCD of two (or more) numbers is the largest possible integer that divides all the numbers exactly, leaving no remainder.

Methods to find GCD.

**(i) Listing factors method.**

Find GCD of 12 and 18.

Factors of 12: 1, 2, 3, 6, 4, 12  
Factor of 18: 1, 2, 3, 6, 9, 18.

Common factors: 1, 2, 3, 6.  
Greatest = 6.  
GCD (12, 18) = 6.

**(ii) Prime factorization method.**

- Write each no. as product of primes.
- Take common primes with the smallest power.

eg: GCD (36, 48)

\\(36=2^2\times3^2\\)  
\\(48=2^4\times3\\).

Common primes: \\(2^2,3^1\\).  
\\(\therefore\\) GCD \\(=2^2\times3=12\\).

### Page 2 — Euclidean algorithm

**(iii) Euclidean Algorithm**

- An efficient way to find the GCD (a, b)
- Uses theorem that:

<div class='formulabox'>

$$\gcd(a,b)=\gcd(b,a\bmod b)$$

</div>

Algorithm:

```text
Euclid (a, b)
    if (b = 0) then return a;
    else return Euclid (b, a mod b);
```

\\(a=bq+r\\).  
Std. division form.  
Dividend = (Divisor × Quotient) + Remainder.

**Key rule:** \\(\gcd(a,b)=\gcd(b,a)\\). Order does not matter in GCD. So if \\(b>a\\), we simply swap the numbers and continue.

In case if \\(b>a\\) (swap first).

eg: \\(\gcd(18,48)\\) becomes \\(\gcd(48,18)\\). Now we can apply Euclidean Algorithm. Here in this example, 48 is the dividend, 18 is the divisor. So apply formula:

\\(48=18\times2+12\\), 2 is the quotient, 12 is the remainder.

<div class='questionbox'>

### Page 3 — Euclidean algorithm examples

\\(\gcd(a,b)=\gcd(b,a\bmod b)\\)

\\(\gcd(48,18)=\gcd(18,12)\\), as \\(a\bmod b\\) is the remainder which is 12 in step 1.

Step 2: \\(18=12\times1+6\\), so \\(\gcd(12,6)\\).  
Step 3: \\(12=6\times2+0\\), so \\(\gcd(6,0)\\), return \\(a\\).  
\\(\therefore a=b\\).  
\\(\therefore\gcd(18,48)=6\\).

**Problems on Euclidean Algorithm.**

1. \\(\gcd(1970,1066)\\)

\\(1970=1066\times1+904\\)  
\\(1066=904\times1+162\\)  
\\(904=162\times5+94\\)  
\\(162=94\times1+68\\)  
\\(94=68\times1+26\\)  
\\(68=26\times2+16\\)  
\\(26=16\times1+10\\)  
\\(16=10\times1+6\\)  
\\(10=6\times1+4\\)  
\\(6=4\times1+2\\)  
\\(4=2\times2+0\\)

\\(\therefore\gcd(1970,1066)=2\\).

### Page 4 — More GCD examples

1. Find \\(\gcd(294,756)\\).

Here \\(a<b\\) (swap), \\(\gcd(756,294)\\), so 756 is dividend, 294 is divisor.

Euclidean Algorithm steps:

\\(756=294\times2+168\\)  
\\(294=168\times1+126\\)  
\\(168=126\times1+42\\)  
\\(126=42\times3+0\\)

\\(\therefore\gcd(756,294)=42\\).  
// \\(\gcd(294,756)=42\\).

**GCD of more than 2 no.**  
\\(\gcd(a,b,c)=\gcd(\gcd(a,b),c)\\).

1. Find \\(\gcd(24,36,60)\\).

Find first: \\(\gcd(24,36)=?\\)  
\\(\gcd(24,36)=\gcd(36,24)\\)  
\\(36=24\times1+12\\)  
\\(24=12\times2+0\\)  
\\(\therefore\gcd(24,36)=12\\).

Now \\(\gcd(12,60)\\): \\(60=12\times5+0\\), \\(\gcd(12,0)\\) returns 12.  
\\(\therefore\gcd(24,36,60)=12\\).

</div>
### Page 5 — Modular arithmetic operations

**Modular Arithmetic operations.**

1. \\([(a\bmod n)+(b\bmod n)]\bmod n=(a+b)\bmod n\\)
2. \\([(a\bmod n)-(b\bmod n)]\bmod n=(a-b)\bmod n\\)
3. \\([(a\bmod n)\times(b\bmod n)]\bmod n=(a\times b)\bmod n\\)

**Properties of congruence**

1. \\(a\equiv b\pmod n\\) if \\(n\mid(a-b)\\)
2. \\(a\equiv b\pmod n\\) implies \\(b\equiv a\pmod n\\).
3. \\(a\equiv b\pmod n\\) and \\(b\equiv c\pmod n\\) imply \\(a\equiv c\pmod n\\).

**Modular Exponential.**

<div class='formulabox'>

$$a^b\bmod n=[(a\bmod n)^b]\bmod n$$

</div>

Exponentiation is performed by repeated multiplication, as in ordinary arithmetic.

eg: Find \\(11^7\bmod13\\).

First find \\(a^b\bmod n=(a\bmod n)^b\bmod n\\).  
\\(11^7\bmod13=(11\bmod13)^7\bmod13\\).

We can use Modular arithmetic operations, so we can write:

\\(11^7\bmod13=(11^1\times11^2\times11^4)\bmod13\\)  
\\(11^1\bmod13=11\\)  
\\(11^2\bmod13=121\bmod13=4\bmod13\\)  
\\(11^4=(11^2)^2=4^2\bmod13=16\bmod13=3\bmod13\\)

\\(\therefore11^7=11^1\times11^2\times11^4\bmod13\\)  
\\(=11\times4\times3\bmod13=132\bmod13=2\bmod13\\).

<div class='questionbox'>

### Pages 6–8 — Modular exponentiation problems

**Problems**

1. Find \\(23^3\bmod30\\).

\\(23^3\bmod30=23^1\times23^2\bmod30\\).  
\\(23\bmod30=23\\).  
\\(23^2=23^2\bmod30=529\bmod30=19\bmod30\\).  
\\(\therefore23^3\bmod30=23\times19\bmod30=437\bmod30=17\bmod30\\).

1. Find \\(31^{500}\bmod30\\).

\\(31\bmod30=1\\).  
\\(\therefore1^{500}\bmod30=1\\).

1. Solve \\(88^7\bmod187\\).

\\(88^7\bmod187=88^1\times88^2\times88^4\bmod187\\).  
\\(88\bmod187=88\\).  
\\(88^2=7744\bmod187=77\bmod187\\).  
\\(88^4=(88^2)^2=77^2\bmod187=5929\bmod187=132\bmod187\\).  
Then \\(88^7\bmod187=88\times77\times132\bmod187=11\\).

1. Solve \\(3^{100}\bmod29\\).

\\(3^{100}=3^{64}\times3^{32}\times3^4\bmod29\\).  
\\(3^1\bmod29=3\\); \\(3^2\bmod29=9\\); \\(3^4=81\bmod29=23\\).  
\\(3^8=23^2\bmod29=529\bmod29=7\\).  
\\(3^{16}=7^2\bmod29=49\bmod29=20\\).  
\\(3^{32}=20^2\bmod29=400\bmod29=23\\).  
\\(3^{64}=23^2\bmod29=529\bmod29=7\\).  
\\(3^{100}\bmod29=7\times23\times23\bmod29=20\\).

1. Find \\(237\times489\bmod50\\). (Using M.A operation)  
   \\(237\bmod50\times489\bmod50=37\bmod50\times39\bmod50\\)  
   \\(=37\times39\bmod50=1443\bmod50=43\bmod50\\).

**Homework.**

1. Find \\(\gcd(7654321,1234567)\\). Ans: 1.
2. Find \\(\gcd(58324,24582)\\). Ans: 1.

If \\(\gcd(a,m)=1\\) \\(\Rightarrow\\) find \\(x\\) such that \\(a\times x\equiv1\pmod m\\).

</div>
<div class='questionbox'>

### Pages 9–13 — Extended Euclidean Algorithm and modular inverse

**Extended Euclidean Algorithm.**

eg. formula: \\(ax+by=1\\).

eg: find the modular inverse of 17 mod 43. If we find \\(\gcd(17,43)=1\\), then apply extended Euclidean rule.

\\(ax\equiv1\pmod m\\) or \\(ax+my=1\\).  
\\(17x+43y=1\\), then find value of \\(x\\).  
\\(\Rightarrow17x\equiv1\pmod{43}\\).

**Rule 1: Try and error method.** Try up to \\(x=42\\), to get the value of 1.

If \\(x=1\\), \\(17\times1\not\equiv1\pmod{43}\\).  
If \\(x=2\\), \\(17\times2\not\equiv1\pmod{43}\\).  
...  
If \\(x=38\\), \\(17\times38=646\equiv1\pmod{43}\\), since \\(646=15\times43+1\\).  
\\(\therefore x=38\\) is the inverse of 17 mod 43.

**Rule 2: Table method.**

Extended Euclid \\((m,b)\\):

1. \\((A_1,A_2,A_3)=(1,0,m)\\); \\((B_1,B_2,B_3)=(0,1,b)\\).
2. If \\(B_3=0\\), return \\(A_3=\gcd(m,b)\\); no inverse.
3. If \\(B_3=1\\), return \\(B_3=\gcd(m,b)\\); \\(B_2=b^{-1}\bmod m\\).
4. \\(q=A_3\operatorname{div}B_3\\).
5. \\((T_1,T_2,T_3)=(A_1-qB_1,A_2-qB_2,A_3-qB_3)\\).
6. \\((A_1,A_2,A_3)=(B_1,B_2,B_3)\\).
7. \\((B_1,B_2,B_3)=(T_1,T_2,T_3)\\).
8. goto 2 (step 2).

Note: \\(A_3>B_3\\), as \\(A_3\\) is the dividend, \\(B_3\\) is the divisor.

Find modular inverse of 17 mod 43. \\(m=43,b=17\\). Initialize \\((A_1,A_2,A_3)=(1,0,43)\\), \\((B_1,B_2,B_3)=(0,1,17)\\).

| q   |  A1 |  A2 |  A3 | T1/B1 | T2/B2 | T3/B3 |
| --- | --: | --: | --: | ----: | ----: | ----: |
| —   |   1 |   0 |  43 |     0 |     1 |    17 |
| 2   |   1 |   0 |  17 |     1 |    -2 |     9 |
| 1   |   1 |  -2 |   9 |    -1 |     3 |     8 |
| 1   |  -1 |   3 |   8 |     2 |    -5 |     1 |

Here \\(B_3=1\\), so \\(B_2=-5\\), \\(17^{-1}\bmod43=-5\\). Make inverse positive: \\(-5+43=38\\). Therefore modular inverse of 17 mod 43 = 38.

**Rule 3: Back substitution**

A number \\(x\\) is the modular inverse of 17 mod 43 if \\(17x\equiv1\pmod{43}\\). First check if inverse exists: \\(\gcd(17,43)=1\\), inverse exists. Use extended Euclidean Algorithm to find \\(17x+43y=1\\).

Step 1: solve \\(A=BQ+R\\).

\\(43=17\times2+9\\)  
\\(17=9\times1+8\\)  
\\(9=8\times1+1\\)  
\\(8=1\times8+0\\).

Step 2: Back substitute to express 1:

\\(1=9-8\times1\\)  
\\(8=17-9\\)  
\\(1=9-(17-9)=2\times9-17\\)  
From (i) \\(9=43-17\times2\\).  
So \\(1=2(43-17\times2)-17=2\times43-5\times17\\).

\\(\therefore17\times(-5)\equiv1\pmod{43}\\). Make inverse positive, \\(x=38\\).  
\\(\therefore17^{-1}\bmod43=38\\).

**Homework:**

Q.1 Compute the modular inverse of 23 mod 120. Ans: 47.  
Q.2 Find the inverse of 550 mod 1759. Ans: \\(x=355\\).  
Q.3 Compute \\(\gcd(85,289)\\). Using extended Euclids algorithms, obtain \\(x\\) and \\(y\\) such that \\(85x+289y=\gcd(85,289)\\).  
Ans: \\(\gcd(85,289)=17\\); using Table/Back substitution \\(x=7,y=-2\\).

</div>
<div class='questionbox'>

## Module 1 notes — part 2 (8 pages)

### Page 1 — Relatively prime (co-prime nos)

Two nos are said to be relatively prime, if they have no prime factor in common, and their common factor is 1.

If \\(\gcd(a,b)=1\\) then ‘a’ & ‘b’ are relatively prime nos.

**Problems on Relatively prime**

1. Are 4 and 13 relatively prime?

| Divisor        | 4       | 13    |
| -------------- | ------- | ----- |
| Divisors       | 1, 2, 4 | 1, 13 |
| Common divisor | 1       | 1     |
| GCD            | 1       | 1     |

ANS: Yes, 4 and 13 are relatively prime.

1. Are 15 and 21 relatively prime?

| Divisor        | 15          | 21          |
| -------------- | ----------- | ----------- |
| Divisors       | 1, 3, 5, 15 | 1, 3, 7, 21 |
| Common divisor | 1, 3        | 1, 3        |
| GCD            | 3           | 3           |

ANS: No, 15 and 21 are not relatively prime as its common gcd is not 1.

### Pages 2–5 — Fermat’s theorem

**Fermat’s theorem**

Definition: If ‘p’ is a prime no and ‘a’ is a positive integer not divisible by ‘p’, then

<div class='formulabox'>

$$a^{p-1}\equiv1\pmod p$$

</div>

or \\(a^p\equiv a\pmod p\\), where ‘p’ is prime and \\(\gcd(a,p)=1\\).

\\(\Rightarrow\\) Used in public key cryptography.

1. Is F.T true for \\(p=13\\) and \\(a=11\\)?

\\(p-1=12\\). \\(\gcd(11,13)=1\\), so apply Fermat’s theorem. Check \\(11^{12}\bmod13=1\\):

\\(11^1\bmod13=11\\), \\(11^2\bmod13=121\bmod13=4\\), \\(11^4=(11^2)^2=4^2\bmod13=3\\), \\(11^8=(11^4)^2=3^2\bmod13=9\\).  
\\(11^{12}=11^8\times11^4\bmod13=9\times3=27\bmod13=1\\).  
\\(\therefore\\) Yes, Fermat’s theorem is true for \\(p=13\\) and \\(a=11\\).

1. Using Fermat theorem evaluate \\(5^{284}\bmod7\\).

\\(p=7,a=5\\), p is prime and \\(\gcd(5,7)=1\\). Then \\(5^6\equiv1\pmod7\\).  
\\(284=6\times47+2\\), so \\(5^{284}=(5^6)^{47}\times5^2\bmod7=1^{47}\times25\bmod7=4\\).  
\\(\therefore5^{284}\bmod7=4\\).

1. Using Fermat’s theorem evaluate \\(3^{100}\bmod7\\).

\\(a=3,p=7\\), 7 is a prime no. and \\(\gcd(3,7)=1\\). Apply Fermat’s theorem: \\(3^6\equiv1\pmod7\\).  
\\(100=6\times16+4\\).  
\\(3^{100}\bmod7=(3^6)^{16}\times3^4\bmod7=1^{16}\times81\bmod7=4\\).  
\\(\therefore3^{100}\bmod7=4\\).

H.M. Using F.T find \\(5^{100}\bmod11\\). Ans: \\(5^{100}\bmod11=1\\).

### Pages 5–8 — Euler Totient Function and Euler’s theorem

**Euler Totient Function \\(\phi(n)\\)**

Definition: No. of +ve integers less than ‘n’ that are relatively prime to n.

eg. for \\(n=10\\), complete set of residues is \\(\{0,1,2,3,4,5,6,7,8,9\}\\). Reduced set of residues is \\(\{1,3,7,9\}\\). This is called Euler Totient function \\(\phi(n)\\).  
eg. Find \\(\phi(5)\\). Numbers less than 5 are 1, 2, 3, 4; each is relatively prime to 5. \\(\therefore\phi(5)=4\\).

OR equation can be written as:

1. for p (p prime), \\(\phi(p)=p-1\\).
2. for \\(p\cdot q\\) (p, q prime), \\(\phi(pq)=(p-1)(q-1)\\). eg: \\(\phi(21)=(3-1)(7-1)=2\times6=12\\).
3. \\(n=p^k\\), \\(\phi(n)=n(1-\frac1p)\\). eg: \\(n=8=2^3,p=2,k=3\\); \\(\phi(8)=8(1-\frac12)=4\\). OR list relatively prime values to get \\(\phi(8)=4\\).

**Euler’s theorem**

Definition: For every positive integer ‘a’ and ‘n’ which are said to be relatively prime, then if \\(\gcd(a,n)=1\\),

<div class='formulabox'>

$$a^{\phi(n)}\equiv1\pmod n$$

</div>

where \\(\phi(n)\\) is Euler’s Totient function, which gives the number of positive integers less than or equal to n that are coprime with n.

**Problems**

1. Does E.T holds true for \\(a=10\\) and \\(n=11\\)?

\\(\gcd(10,11)=1\\), yes. \\(\phi(11)=11-1=10\\).  
\\(10^{10}\equiv1\pmod{11}\\). OR \\(10\equiv-1\pmod{11}\\), so \\((-1)^{10}\equiv1\pmod{11}\\). Hence proved.

1. Compute \\(\phi(28)\\). Using \\(\phi(28)\\), compute \\(3^{20}\bmod28\\).

Prime factorization of 28: \\(28=2^2\times7\\).  
\\(\phi(28)=28(1-\frac12)(1-\frac17)=12\\).  
\\(\gcd(3,28)=1\\), so apply Euler’s theorem: \\(3^{12}\equiv1\pmod{28}\\).  
But we need \\(3^{20}\bmod28\\). \\(20=12\times1+8\\), so \\(3^{20}=3^{12}\times3^8\bmod28=1^{12}\times3^8\bmod28\\).  
\\(3^2\bmod28=9\\); \\(3^4=9^2\bmod28=81\bmod28=25\\); \\(3^8=25^2\bmod28=625\bmod28=9\\).  
\\(\therefore3^{20}\bmod28=9\\).

H.M. 1) Using Fermat’s theorem, compute \\(7^{222}\equiv12\pmod{3}\\). Ans: 12.  
2) Using Euler’s theorem, compute \\(9^{100}\bmod35\\). Ans: 16.

</div>
## Module 1 notes — part 3 (20 pages)

### Pages 1–2 — Types of inverse in modular arithmetic

**Types of Inverse in Modular arithmetic.**

1. Additive inverse \\(\Rightarrow a+b\equiv0\pmod n\\).
2. Multiplicative inverse \\(\Rightarrow a\times b\equiv1\pmod n\\).

eg: Additive inverse. For a number a, its additive inverse b (mod n) satisfies \\(a+b\equiv0\pmod n\\), always exists for every integer a.

**Problems on Additive inverse.**

(a) Find additive inverse of 3 mod 10. \\(a=3,n=10\\). \\(3+b\equiv0\pmod{10}\\). If \\(b=7\\), \\(3+7\equiv0\pmod{10}\\). ✓

(b) 2 mod 11, find additive inverse. \\(a=3,n=11\\). \\(3+b\equiv0\pmod{11}\\). If \\(b=8\\), \\(3+8\equiv0\pmod{11}\\). ✓

**2. Multiplicative Inverse**

For a number ‘a’, its multiplicative inverse ‘b’ (mod n) satisfies \\(a\times b\equiv1\pmod n\\).

Condition: \\(\gcd(a,n)=1\\). If GCD is more than one, inverse does not exist.

Example: 3 (mod 10). Find inverse of 3 mod 10.  
\\(3\times b\equiv1\pmod{10}\\). If \\(b=7\\), then \\(3\times7=21\equiv1\pmod{10}\\). So 7 is inverse of 3 mod 10.

<div class='questionbox'>

### Pages 3–8 — Problems on CRT

**Problems on CRT**

1. Given \\(x\equiv2\pmod3\\) and \\(x\equiv2\pmod7\\), find x.  
   \\(M=3\times7=21\\), \\(M_1=7,M_2=3\\); find inverses \\(M_1^{-1}\\) mod 3 and \\(M_2^{-1}\\) mod 7.  
   \\(7M_1^{-1}\equiv1\pmod3\Rightarrow M_1^{-1}=1\\); \\(3M_2^{-1}\equiv1\pmod7\Rightarrow M_2^{-1}=5\\).  
   \\(x=(a_1M_1M_1^{-1}+a_2M_2M_2^{-1})\bmod M\\)  
   \\(=(2\times7\times1+2\times3\times5)\bmod21=44\bmod21=2\\).  
   \\(\therefore x=2\\).

2. Find the value of x for the given set of congruences: \\(x\equiv1\pmod3, x\equiv2\pmod5, x\equiv3\pmod7\\).  
   \\(M=3\times5\times7=105\\). \\(M_1=35,M_2=21,M_3=15\\).  
   \\(x=(a_1M_1M_1^{-1}+a_2M_2M_2^{-1}+a_3M_3M_3^{-1})\bmod M\\).  
   \\(=1\times35\times2+2\times21\times1+3\times15\times1=181\bmod105=76\\).

3. Solve using CRT: \\(x\equiv5\pmod6, x\equiv2\pmod7\\).  
   Here \\(a_1=5,a_2=2,m_1=6,m_2=7\\). \\(M=42,M_1=7,M_2=6\\). Inverses: \\(7^{-1}\bmod6=1\\), \\(6^{-1}\bmod7=6\\).  
   \\(x=(5\times7\times1+2\times6\times6)\bmod42=107\bmod42=23\\).

</div>
<div class='questionbox'>

### Pages 9–10 — Testing for primality

**Testing for Primality**

**Miller Rabin Algorithm**

It is based on prime property that result from Fermat’s theorem.

Algorithm:

1. \\(n-1=2^k\cdot q\\), find the integers \\(k\ge1,q\\) odd.
2. Select a random integer \\(a\\), \\(1<a<n-1\\).
3. If \\(a^q\equiv1\pmod n\\), then return “inconclusive”.
4. For \\(j=0\\) to \\(k-1\\), do:
   - If \\(a^{2^jq}\equiv-1\pmod n\\), then return “inconclusive”.
5. Return “composite”.

Check whether 51 is a prime or composite.  
\\(n-1=50=2\times25\\), so \\(k=1,q=25\\). Choose \\(a=2\\). Check \\(2^{25}\bmod51\\); the result is not 1 or -1, so it is composite.

</div>
<div class='questionbox'>

### Pages 11–12 — Primitive roots

**Primitive roots**

a is said to be a primitive root of prime no ‘p’ mod p, if \\(a^1\bmod p,a^2\bmod p,\ldots,a^{p-1}\bmod p\\) are all distinct (non-zero residues).

eg: Is 2 a primitive root of 7?

\\(2^1\bmod7=2\\)  
\\(2^2\bmod7=4\\)  
\\(2^3\bmod7=1\\)  
\\(2^4\bmod7=2\\)  
\\(2^5\bmod7=4\\)  
\\(2^6\bmod7=1\\)

As results show only \\(\{2,4,1\}\\) and not all non-zero remainders \\(\{1,2,3,4,5,6\}\\), so 2 is not a primitive root mod 7.

Check whether 3 is a primitive root mod 7. Its powers modulo 7 produce all non-zero residues; hence 3 is a primitive root modulo 7.

</div>
<div class='questionbox'>

### Pages 13–16 — Discrete logarithms

**Discrete Logarithms**

Discrete logarithm is used to keep records safe, that is, to find exponent. In Diffie-Hellman we use discrete logs to build secret keys. In an eavesdropper’s perspective, breaking the key is the exponent.

\\(x=\log_a b\pmod p\\), where x is the exponent, a is the base, and b is the output.

In normal math, we write \\(2^3=8\\), so \\(x=\log_2 8=3\\).

But in cryptography, discrete logarithm: \\(x=\log_a b\pmod p\\) \\(\Leftrightarrow a^x\equiv b\pmod p\\). If a is a primitive root modulo p, only discrete logarithms are used.

Problem: Is 4 a primitive root modulo 7? To use check each \\(a\\) in primitive root: \\(4^1\bmod7=4\\), \\(4^2\bmod7=2\\), \\(4^3\bmod7=1\\). It does not give all non-zero residues. So no.

eg: Let b=4 then base a=2, p=7, b=4.  
\\(x=\log_2 4\pmod7\\). We can write as \\(2^x\equiv4\pmod7\\). If \\(x=2\\), \\(2^2\equiv4\pmod7\\). \\(\therefore x=2\\).

Solve \\(\log_2 1\pmod7\\): \\(2^x\equiv1\pmod7\\). If \\(x=0\\), \\(2^0=1\pmod7\\). value of x=0.

</div>
<div class='questionbox'>

### Pages 17–20 — More discrete logarithm and primitive root examples

Given \\(\log_2 3\pmod7\\), find value of x.  
\\(2^x\equiv3\pmod7\\). Powers of 2 mod 7: \\(2^1=2\\), \\(2^2=4\\), \\(2^3=1\\), then repeat. There is no x for which this equals 3; so no solution.

**Primitive roots (continued)**

For a prime p, a primitive root has powers that give every non-zero residue modulo p. For modulo 7 the table of powers of 3 is:

| exponent        |   0 |   1 |   2 |   3 |   4 |   5 |   6 |
| --------------- | --: | --: | --: | --: | --: | --: | --: |
| \\(3^x\bmod7\\) |   1 |   3 |   2 |   6 |   4 |   5 |   1 |

The first six powers give \\(1,3,2,6,4,5\\), all non-zero residues, so 3 is a primitive root modulo 7.

**Discrete logarithm table**

| \\(x\\)         |   0 |   1 |   2 |   3 |   4 |   5 |
| --------------- | --: | --: | --: | --: | --: | --: |
| \\(3^x\bmod7\\) |   1 |   3 |   2 |   6 |   4 |   5 |
| \\(\log_3(a)\\) |   0 |   1 |   2 |   3 |   4 |   5 |

If \\(a\\) is a primitive root, we can write \\(x=\log_a b\pmod p\\). To find x, solve \\(a^x\equiv b\pmod p\\).

</div>
---

The handwritten examples sometimes contain arithmetic slips or inconsistent labels. They are transcribed as written; the original scan should be consulted when exact pen strokes or crossed-out work matter.
