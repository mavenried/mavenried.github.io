#!/usr/bin/env python3

from math import gcd


def extended_gcd_steps(a: int, b: int) -> tuple[int, int, int, list[str]]:
    old_r, r = abs(a), abs(b)
    old_x, x = 1, 0
    old_y, y = 0, 1
    steps: list[str] = []

    while r:
        q, remainder = divmod(old_r, r)
        steps.append(
            f"{old_r} = {q} * {r} + {remainder}; "
            f"current remainder coefficients: ({old_x}, {old_y}) and ({x}, {y})"
        )
        old_r, r = r, remainder
        old_x, x = x, old_x - q * x
        old_y, y = y, old_y - q * y

    if a < 0:
        old_x = -old_x
    if b < 0:
        old_y = -old_y
    return old_r, old_x, old_y, steps


def show_extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    g, x, y, steps = extended_gcd_steps(a, b)
    print("Euclidean division steps:")
    for step in steps:
        print(f"  {step}")
    print(f"Bezout identity: {a} * ({x}) + {b} * ({y}) = {g}")
    return g, x, y


def modular_power(base: int, exponent: int, modulus: int) -> int:
    if modulus <= 0:
        raise ValueError("The modulus must be a positive integer.")
    if exponent < 0:
        raise ValueError("The exponent must be non-negative.")

    result = 1 % modulus
    factor = base % modulus
    power = exponent
    print(f"Reduce the base: {base} ≡ {factor} (mod {modulus}).")
    print("Use repeated squaring, multiplying the result when the exponent is odd:")

    if power == 0:
        print(
            f"  Any number to the zero power is 1, so the answer is 1 mod {modulus} = {result}."
        )
        return result

    while power > 0:
        bit = "odd" if power % 2 else "even"
        if power % 2:
            before = result
            result = (result * factor) % modulus
            print(
                f"  exponent {power} is {bit}: result = "
                f"({before} * {factor}) mod {modulus} = {result}"
            )
        else:
            print(f"  exponent {power} is {bit}: keep result = {result}")

        power //= 2
        if power:
            square = (factor * factor) % modulus
            print(f"  square the factor: {factor}^2 mod {modulus} = {square}")
            factor = square

    print(f"Therefore {base}^{exponent} ≡ {result} (mod {modulus}).")
    return result


def modular_inverse(value: int, modulus: int) -> int | None:
    if modulus <= 1:
        raise ValueError("The modulus must be greater than 1.")
    reduced = value % modulus
    print(f"Reduce the value: {value} ≡ {reduced} (mod {modulus}).")
    g, x, _ = show_extended_gcd(reduced, modulus)
    if g != 1:
        print(f"Since gcd({reduced}, {modulus}) = {g}, no inverse exists.")
        return None

    inverse = x % modulus
    print(f"The coefficient {x} gives {reduced} * ({x}) ≡ 1 (mod {modulus}).")
    print(f"Reduce the coefficient: {x} mod {modulus} = {inverse}.")
    print(
        f"Inverse: {inverse} (check: ({reduced} * {inverse}) mod {modulus} = {(reduced * inverse) % modulus})."
    )
    return inverse


def solve_linear_congruence(a: int, b: int, modulus: int) -> list[int]:
    if modulus <= 0:
        raise ValueError("The modulus must be a positive integer.")
    a_mod, b_mod = a % modulus, b % modulus
    print(f"Reduce coefficients: a ≡ {a_mod}, b ≡ {b_mod} (mod {modulus}).")
    g = gcd(a_mod, modulus)
    print(f"Compute gcd(a, n) = gcd({a_mod}, {modulus}) = {g}.")

    if b_mod % g:
        print(f"{g} does not divide {b_mod}; the congruence has no solution.")
        return []

    a_reduced, b_reduced, n_reduced = a_mod // g, b_mod // g, modulus // g
    print(f"Since {g} divides both sides, divide through by {g}:")
    print(f"  {a_reduced} * x ≡ {b_reduced} (mod {n_reduced}).")

    if n_reduced == 1:
        first_solution = 0
    else:
        print("Find the inverse of the reduced coefficient:")
        inv = modular_inverse(a_reduced, n_reduced)
        assert inv is not None  # gcd(a_reduced, n_reduced) is 1 by construction
        first_solution = (inv * b_reduced) % n_reduced
        print(
            f"Multiply by the inverse: x ≡ ({inv} * {b_reduced}) "
            f"mod {n_reduced} = {first_solution}."
        )

    solutions = sorted({(first_solution + k * n_reduced) % modulus for k in range(g)})
    print(f"There are {g} solution(s) modulo {modulus}: {solutions}.")
    for solution in solutions:
        print(
            f"  Check x={solution}: ({a} * {solution}) mod {modulus} = {(a * solution) % modulus} (target {b_mod})."
        )
    return solutions


def solve_two_congruences(a: int, m: int, b: int, n: int) -> int | None:
    if m <= 1 or n <= 1:
        raise ValueError("Both moduli must be greater than 1.")
    if gcd(m, n) != 1:
        print(f"The moduli are not coprime: gcd({m}, {n}) = {gcd(m, n)}.")
        print("This two-congruence solver requires coprime moduli.")
        return None

    a_mod, b_mod = a % m, b % n
    print(f"Reduce the residues: x ≡ {a_mod} (mod {m}), x ≡ {b_mod} (mod {n}).")
    print(f"Write x = {a_mod} + {m}k, then substitute into the second congruence:")
    rhs = (b_mod - a_mod) % n
    coefficient = m % n
    print(f"  {coefficient}k ≡ {rhs} (mod {n}).")
    inverse = modular_inverse(coefficient, n)
    assert inverse is not None
    k = (inverse * rhs) % n
    print(f"  k ≡ ({inverse} * {rhs}) mod {n} = {k}.")

    combined_modulus = m * n
    solution = (a_mod + m * k) % combined_modulus
    print(f"Substitute back: x = {a_mod} + {m}({k}) = {a_mod + m * k}.")
    print(f"Reduce modulo {combined_modulus}: x ≡ {solution} (mod {combined_modulus}).")
    print(
        f"Check: {solution} mod {m} = {solution % m}; {solution} mod {n} = {solution % n}."
    )
    return solution


def read_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Please enter an integer.")


def main() -> None:
    print("Modular Arithmetic — step-by-step solver")
    print("1. Modular power: a^e mod n")
    print("2. Modular inverse: a^(-1) mod n")
    print("3. Linear congruence: a*x ≡ b (mod n)")
    print("4. Two congruences (Chinese Remainder Theorem)")
    choice = input("Choose 1–4 (or q to quit): ").strip().lower()

    try:
        if choice == "1":
            a = read_int("Base a: ")
            e = read_int("Exponent e (non-negative): ")
            n = read_int("Modulus n (positive): ")
            modular_power(a, e, n)
        elif choice == "2":
            a = read_int("Value a: ")
            n = read_int("Modulus n (> 1): ")
            modular_inverse(a, n)
        elif choice == "3":
            a = read_int("Coefficient a: ")
            b = read_int("Right-hand side b: ")
            n = read_int("Modulus n (positive): ")
            solve_linear_congruence(a, b, n)
        elif choice == "4":
            a = read_int("Residue a in x ≡ a (mod m): ")
            m = read_int("Modulus m: ")
            b = read_int("Residue b in x ≡ b (mod n): ")
            n = read_int("Modulus n (coprime to m): ")
            solve_two_congruences(a, m, b, n)
        elif choice in {"q", "quit", "exit"}:
            print("Goodbye.")
        else:
            print("Choose 1, 2, 3, 4, or q.")
    except ValueError as error:
        print(f"Input error: {error}")


if __name__ == "__main__":
    main()
