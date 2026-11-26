"""Laboratorul 4, varianta 23: K+ = PC-1(KEY) în DES."""

import secrets
import string


PC1 = (
    (57, 49, 41, 33, 25, 17, 9),
    (1, 58, 50, 42, 34, 26, 18),
    (10, 2, 59, 51, 43, 35, 27),
    (19, 11, 3, 60, 52, 44, 36),
    (63, 55, 47, 39, 31, 23, 15),
    (7, 62, 54, 46, 38, 30, 22),
    (14, 6, 61, 53, 45, 37, 29),
    (21, 13, 5, 28, 20, 12, 4),
)


def key_bytes(text: str) -> bytes:
    if len(text) != 8 or not text.isascii() or not text.isprintable():
        raise ValueError("Cheia trebuie să conțină exact 8 caractere ASCII imprimabile.")
    return text.encode("ascii")


def pc1(raw: bytes) -> str:
    """Bitul 1 este bitul cel mai semnificativ al primului octet."""
    if len(raw) != 8:
        raise ValueError("PC-1 primește exact 8 octeți.")
    bits = "".join(f"{byte:08b}" for byte in raw)
    return "".join(bits[position - 1] for row in PC1 for position in row)


def random_key() -> str:
    alphabet = string.ascii_letters + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(8))


def show(text: str) -> None:
    raw = key_bytes(text)
    bits = "".join(f"{byte:08b}" for byte in raw)
    result = pc1(raw)
    print(f"Cheia: {text!r} | HEX: {raw.hex().upper()}")
    print("Codificarea ASCII, de la bitul cel mai semnificativ la cel mai puțin semnificativ:")
    print("Poz.  Caracter  Dec  HEX  Biți       Paritate impară")
    for number, byte in enumerate(raw, 1):
        parity = "da" if bin(byte).count("1") % 2 else "nu"
        print(f"{number:>4}  {chr(byte):>8}  {byte:>3}  {byte:02X}   {byte:08b}   {parity}")
    print("\nBiții cheii (64):", " ".join(bits[i:i + 8] for i in range(0, 64, 8)))
    print("Pozițiile 8,16,...,64 sunt biți de paritate și nu apar în PC-1.\n")
    print("PC-1: poziția sursă -> bitul extras")
    for row_number, row in enumerate(PC1, 1):
        values = "  ".join(f"{position:02d}:{bits[position - 1]}" for position in row)
        output = result[(row_number - 1) * 7:row_number * 7]
        half = "C0" if row_number <= 4 else "D0"
        print(f"{half} rând {row_number if row_number <= 4 else row_number - 4}: {values}  => {output}")
    print("\nC0 =", result[:28])
    print("D0 =", result[28:])
    print("K+ =", " ".join(result[i:i + 7] for i in range(0, 56, 7)))
    print("K+ hex =", f"{int(result, 2):014X}")


def main() -> None:
    print("DES PC-1 | varianta 23: 23 mod 11 = 1, sarcina 2.1")
    print("Tabelul PC-1 (ieșirea se citește pe rânduri):")
    for row in PC1:
        print(" ".join(f"{position:2}" for position in row))
    while True:
        choice = input("[m]anual / [a]leatoriu / [i]eșire: ").strip().lower()
        if choice == "i":
            return
        if choice == "a":
            show(random_key())
        elif choice == "m":
            try:
                show(input("Cheia de 8 caractere ASCII: "))
            except ValueError as error:
                print("Eroare:", error)
        else:
            print("Alegeți m, a sau i.")


if __name__ == "__main__":
    main()
