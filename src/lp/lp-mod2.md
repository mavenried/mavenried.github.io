<div align="center">
<p class="smol-heading"> LANGUAGE PROCESSORS: MODULE 2 </p>
<p class="big-heading"><b> Compilers </b></p>
</div>

---

<br>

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

| Analysis             | Synthesis         |
| -------------------- | ----------------- |
| Lexical Analysis     | Code Optimization |
| Syntax Analysis      | Target CodeGen    |
| Semantic Analysis    |                   |
| Intermediate CodeGen |                   |
