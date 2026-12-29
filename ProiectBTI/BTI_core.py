"""
Modulul de bază pentru codificarea CRC-8 (polinom 0x07: x^8 + x^2 + x + 1).
Permite validarea dimensiunii și a șirului de biți, calculul CRC-8
și returnarea pașilor intermediari ai împărțirii modulo-2 (XOR).
"""
# Versiunea V1: structura initiala si logica de baza CRC-8

from typing import Dict, Tuple

POLYNOMIAL = "100000111"  # 9 biți corespunzători lui x^8 + x^2 + x + 1


def validate_inputs(length_str: str, bit_string: str) -> Tuple[int, str]:
    """Validează dimensiunea declarată și șirul de biți introdus."""
    try:
        declared_length = int(length_str.strip())
    except ValueError:
        raise ValueError("Dimensiunea șirului trebuie să fie un număr întreg pozitiv.")

    if declared_length <= 0:
        raise ValueError("Dimensiunea șirului trebuie să fie mai mare decât 0.")

    cleaned_bits = bit_string.strip().replace(" ", "")
    if not cleaned_bits:
        raise ValueError("Șirul de biți nu poate fi gol.")

    if any(ch not in ("0", "1") for ch in cleaned_bits):
        raise ValueError("Șirul trebuie să conțină exclusiv caracterele '0' și '1'.")

    if len(cleaned_bits) != declared_length:
        raise ValueError(
            f"Lungimea șirului introdus ({len(cleaned_bits)}) nu corespunde "
            f"cu dimensiunea specificată ({declared_length})."
        )

    return declared_length, cleaned_bits


def compute_crc8(bit_string: str, polynomial: str = POLYNOMIAL) -> Dict[str, object]:
    """
    Calculează codul CRC-8 prin împărțire polinomială modulo-2 (XOR).
    Returnează dicționar cu: datele originale, polinomul, restul CRC-8 (8 biți),
    hexa, mesajul codificat final și lista pașilor de calcul.
    """
    poly_len = len(polynomial)
    padded_bits = list(bit_string + "0" * (poly_len - 1))
    steps = []

    for i in range(len(bit_string)):
        if padded_bits[i] == "1":
            before = "".join(padded_bits[i : i + poly_len])
            for j in range(poly_len):
                padded_bits[i + j] = "0" if padded_bits[i + j] == polynomial[j] else "1"
            after = "".join(padded_bits[i : i + poly_len])
            steps.append(f"Poziția {i:02d}: {before} XOR {polynomial} = {after}")

    crc_bits = "".join(padded_bits[-(poly_len - 1) :])
    crc_hex = f"0x{int(crc_bits, 2):02X}"
    encoded_message = bit_string + crc_bits

    return {
        "data": bit_string,
        "polynomial": polynomial,
        "crc_bits": crc_bits,
        "crc_hex": crc_hex,
        "encoded": encoded_message,
        "steps": steps,
    }


def verify_crc8(encoded_message: str, polynomial: str = POLYNOMIAL) -> bool:
    """Verifică integritatea unui mesaj codificat (restul trebuie să fie 00000000)."""
    poly_len = len(polynomial)
    work = list(encoded_message)
    for i in range(len(encoded_message) - (poly_len - 1)):
        if work[i] == "1":
            for j in range(poly_len):
                work[i + j] = "0" if work[i + j] == polynomial[j] else "1"
    remainder = "".join(work[-(poly_len - 1) :])
    return remainder == "0" * (poly_len - 1)


def run_cli() -> None:
    """Interfață în linia de comandă (CLI) pentru testare rapidă."""
    print("=== Codificator CRC-8 (Polinom 0x07: 100000111) ===")
    length_str = input("Introdu dimensiunea șirului de biți: ")
    bit_string = input("Introdu șirul de biți (doar 0 și 1): ")

    try:
        _, valid_bits = validate_inputs(length_str, bit_string)
        result = compute_crc8(valid_bits)
        print("\n--- Rezultat ---")
        print(f"Date originale : {result['data']}")
        print(f"Cod CRC-8      : {result['crc_bits']} ({result['crc_hex']})")
        print(f"Mesaj codificat: {result['encoded']}")
        print(f"Verificare OK  : {verify_crc8(str(result['encoded']))}")
    except ValueError as err:
        print(f"\n[EROARE] {err}")


if __name__ == "__main__":
    run_cli()
