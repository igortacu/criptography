"""RSA, ElGamal și Diffie–Hellman pentru mesajul cerut la laboratorul 5.

Cheile din results.json sunt doar date de demonstrație; programul generează altele
la fiecare rulare. RSA și ElGamal folosesc formulele din curs, fără padding.
"""

import hashlib
import json
import secrets
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


P = int(Path(__file__).with_name("p.txt").read_text(encoding="ascii"))
G = 2
Q = (P - 1) // 2
MESSAGE = "Tacu Igor"


def encode_ascii(text: str):
    raw = text.encode("ascii")
    if not raw:
        raise ValueError("Mesajul este gol.")
    return raw, int.from_bytes(raw, "big")


def decode_ascii(number: int, length: int) -> str:
    return number.to_bytes(length, "big").decode("ascii")


def secret_exponent() -> int:
    # 256 biți, peste minimul de 225 biți indicat pentru ffdhe2048 în RFC 7919.
    return secrets.randbits(256) | (1 << 255)


def rsa_example(message: int, length: int) -> dict:
    private = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    numbers = private.private_numbers()
    p, q = numbers.p, numbers.q
    e, n = numbers.public_numbers.e, numbers.public_numbers.n
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    assert n.bit_length() == 2048 and message < n
    assert (e * d) % phi == 1
    cipher = pow(message, e, n)
    recovered = pow(cipher, d, n)
    assert recovered == message
    return {
        "p": str(p), "q": str(q), "n": str(n), "n_bits": n.bit_length(),
        "phi": str(phi), "e": e, "d": str(d), "cipher": str(cipher),
        "decrypted_number": str(recovered),
        "decrypted_text": decode_ascii(recovered, length),
    }


def elgamal_example(message: int, length: int) -> dict:
    assert message < P
    x = secret_exponent()
    k = secret_exponent()
    y = pow(G, x, P)
    c1 = pow(G, k, P)
    shared = pow(y, k, P)
    c2 = message * shared % P
    recovered = c2 * pow(pow(c1, x, P), -1, P) % P
    assert recovered == message
    return {
        "x": str(x), "y": str(y), "k": str(k),
        "c1": str(c1), "shared": str(shared), "c2": str(c2),
        "decrypted_number": str(recovered),
        "decrypted_text": decode_ascii(recovered, length),
    }


def dh_aes_example(raw: bytes) -> dict:
    a, b = secret_exponent(), secret_exponent()
    public_a, public_b = pow(G, a, P), pow(G, b, P)
    secret_a = pow(public_b, a, P)
    secret_b = pow(public_a, b, P)
    assert secret_a == secret_b
    # Pentru demonstrație codificăm secretul la exact 256 octeți, apoi SHA-256.
    key = hashlib.sha256(secret_a.to_bytes(256, "big")).digest()
    nonce = secrets.token_bytes(12)
    encrypted = AESGCM(key).encrypt(nonce, raw, None)
    recovered = AESGCM(key).decrypt(nonce, encrypted, None)
    assert recovered == raw
    return {
        "a": str(a), "b": str(b), "A": str(public_a), "B": str(public_b),
        "shared": str(secret_a), "aes256_key_hex": key.hex(),
        "nonce_hex": nonce.hex(), "ciphertext_and_tag_hex": encrypted.hex(),
        "decrypted_text": recovered.decode("ascii"),
    }


def make_results(text: str = MESSAGE) -> dict:
    raw, message = encode_ascii(text)
    return {
        "message": text,
        "ascii_decimal_bytes": list(raw),
        "message_hex": raw.hex().upper(),
        "message_decimal": str(message),
        "message_bytes": len(raw),
        "group": {"name": "ffdhe2048", "p_bits": P.bit_length(), "g": G,
                  "p_decimal": str(P), "q_decimal": str(Q)},
        "rsa": rsa_example(message, len(raw)),
        "elgamal": elgamal_example(message, len(raw)),
        "diffie_hellman_aes": dh_aes_example(raw),
    }


def main() -> None:
    results = make_results()
    target = Path(__file__).with_name("results_new.json")
    target.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    print("Mesaj:", results["message"])
    print("ASCII hex:", results["message_hex"])
    print("ASCII zecimal:", results["message_decimal"])
    print("RSA n:", results["rsa"]["n_bits"], "biți; decriptare:",
          results["rsa"]["decrypted_text"])
    print("ElGamal decriptare:", results["elgamal"]["decrypted_text"])
    print("DH secret comun egal; cheie AES-256:",
          results["diffie_hellman_aes"]["aes256_key_hex"])
    print("AES-GCM decriptare:", results["diffie_hellman_aes"]["decrypted_text"])
    print("Pașii numerici compleți:", target)


if __name__ == "__main__":
    main()
