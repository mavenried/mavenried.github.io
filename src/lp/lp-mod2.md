<div align="center">
<p class="smol-heading"> LANGUAGE PROCESSORS: MODULE 2 </p>
<p class="big-heading"><b> Compilers </b></p>
</div>

---

## What is a Compiler?

- A Compiler is a system software
- It translates source programs to target programs
- High Level Language (HLL) compiler will translate a program to Low Level Program (LLP)

---

<div align="center">

```mermaid
flowchart LR
   A(Source Lang)
   -->B[COMPILER]
   B-->C(Errors)
   B-->D(Target Program)

```

Compiler compiles source code into target

---

```mermaid
flowchart TD
   A(Source Code)
   -->|HLL | B[PREPROCESSOR]
   -->|Pure HLL| C[COMPILER]
   -->|Assembly| D[ASSEMBLER]
   --> E(Machine Language Program)

```

Compilation Process

---

</div>

## Compilation Phases

<div align="center">

```mermaid
flowchart TD
   A[Compilation Phases]

   A --- D([Lexical Analysis])
   D --- |tokens|E([Syntax Analysis])
   E --- |"parse tree (syntactically correct)"|F([Semantic Analysis])
   F --- |Semantically correct parse tree|G([Intermediate CodeGen])
   G --- |Intermediate Code| H([Code Optimization])
   H --- |Optimized Intermediate Code| I([Target CodeGen])

```

</div>

### Terminology

| Term    | Definition                                                                          |
| ------- | ----------------------------------------------------------------------------------- |
| Token   | A sequence of characters with a particular meaning. <br> eg. keyword, identifier    |
| Pattern | Rules to identify tokens, represented using regex.<br> eg.\\(\qquad l(l \| d)^\*\\) |
| Lexeme  | Sequence of characters in the source program matched by the pattern.                |

<br>
<div class="questionbox">

Given the statement `a = b + c * 10`, <br>

### a) Lexical Analysis: `a`, `b`, `c`, `10`, `*`, `=`, `+`

-> Scanning.
-> Read character by character.
-> Outputs tokens.

<div align="center">

```mermaid
flowchart LR
A[comparison] --- B[character]
A --- C[pattern]
B --- D[lexeme]
C --- D
```

</div>

| Token                   | Pattern            | Lexeme   |
| ----------------------- | ------------------ | -------- |
| Identifier              | \\(l(l \| d)^\*\\) | \\(a\\)  |
| Assignment operator     | \\(=\\)            | \\(=\\)  |
| Identifier              | \\(l(l \| d)^\*\\) | \\(b\\)  |
| Addition operator       | \\(+\\)            | \\(+\\)  |
| Identifier              | \\(l(l \| d)^\*\\) | \\(c\\)  |
| Multiplication operator | \\(\*\\)           | \\(\*\\) |
| Number                  | \\(d^+\\)          | \\(10\\) |
| Special Symbol          | \\(;\\)            | \\(;\\)  |

<br>

---

### b) Syntax Analysis <br>

input: Tokens : \\(\text{id}\_1 = \text{id}\_2 + \text{id}\_3 \* \text{num}\\) <br>
output: Syntactically correct parse tree <br>

#### CFG: \\(S \rightarrow \text{id} = E;\\) \\(E \rightarrow E + E | E \* E | \text{id} | \text{num}\\)

<div align="center">

```mermaid
flowchart TD
S(S) --- ID1("id(a)")
 S --- EQUAL(=)
 S --- E1(E)
 S --- SC(;)

 E1 --- E2(E)
 E1 --- ADD("\+")
 E1 --- E3(E)

 E2 --- ID2("id(b)")

 E3 --- E4(E)
 E3 --- MUL("\*")
 E3 --- E5(E)

 E4 --- ID3("id(c)")

 E5 --- NUM(10)


```

</div>

### c) Semantic Analysis

input: syntactically correct parse tree <br>
output: semantically correct parse tree

</div>

SNIP

## 3. Left Factoring

Consider the production, \\[A \rightarrow \alpha\beta_1 |\alpha\beta_2 \dots \alpha\beta_n| \gamma\\]
Here, we can fix alpha, and add another NT to handle the rest.
\\[A \rightarrow \alpha A' | \gamma \\]
\\[A' \rightarrow \beta_1|\beta_2|\beta_3 \dots \\]

<div class="questionbox">

### 1. Left factor the given grammar

\\(S \rightarrow iEtS|iEtSeS|a\\) <br>
\\(E \rightarrow b \\)

### Answer 1

\\(S \rightarrow iEtSS' | a \\) <br>
\\(S' \rightarrow \epsilon | eS \\) <br>
\\(E \rightarrow b\\) <br>

### 2. Left factor the given grammar

\\(A \rightarrow aAB|aBc|aAc\\)

### Answer 2

\\(A \rightarrow aA'\\) <br>
\\(A' \rightarrow AA''|Bc \\) <br>
\\(A'' \rightarrow B|c \\) <br>
</div>

## Top Down Parser

- find the leftmost derivation for the input.
- construct a parse tree.
- <u>input</u> to the parser are:
  - string
  - grammar

## Recursive Descent Parser (RD parser)

- considers a set of recursive procedures.

SNIP

### FOLLOW()

1. Place `$` in FOLLOW(\\(S\\)), where \\(S\\) is the start symbol and \\(\$\\) is the right end marker.
2. If there is a production \\(A \rightarrow \alpha B\beta\\), then everything in FIRST(\\(\beta\\)) except for \\(\epsilon\\) is in FOLLOW(\\(B\\)).
3. If there is a production \\(A \rightarrow \alpha B\\) or a production \\(A \rightarrow \alpha \beta B\\) where FIRST(\\(\beta\\)) contains \\(\epsilon\\), then everything in FOLLOW(\\(A\\)) is in FOLLOW(\\(\beta\\))
