"""Educational textbook RSA and ElGamal signatures for lab 6, variant 23.

The signed message is the exact byte content of lab2/plaintext_v23.txt.
HAVAL-256/4 is supplied by the small vendored C++ CLI (build with make).
"""

import argparse
import hashlib
import json
import math
import secrets
import subprocess
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric import rsa

HERE = Path(__file__).resolve().parent
MESSAGE_FILE = HERE.parent / "lab2" / "plaintext_v23.txt"
HASH_CLI = HERE / "haval_cli"
P = int((HERE.parent / "lab5" / "p.txt").read_text(encoding="ascii"))
G = 2
STUDENT_NUMBER = 23
HASH_INDEX = STUDENT_NUMBER % 24 + 1


def haval256_4(data: bytes) -> bytes:
    if not HASH_CLI.is_file():
        raise FileNotFoundError("Build HAVAL first: make -C lab6")
    result = subprocess.run([str(HASH_CLI)], input=data, capture_output=True, check=True)
    digest = bytes.fromhex(result.stdout.decode("ascii").strip())
    if len(digest) != 32:
        raise ValueError("HAVAL-256/4 must return exactly 32 bytes")
    return digest


def rsa_sign(h: int) -> dict:
    private = rsa.generate_private_key(public_exponent=65537, key_size=3072)
    numbers = private.private_numbers()
    p, q = numbers.p, numbers.q
    n, e = numbers.public_numbers.n, numbers.public_numbers.e
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    signature = pow(h, d, n)
    recovered = pow(signature, e, n)
    assert n.bit_length() >= 3072 and recovered == h
    return {
        "p": str(p), "q": str(q), "n": str(n), "n_bits": n.bit_length(),
        "phi": str(phi), "e": e, "d": str(d),
        "signature": str(signature), "verified_hash_decimal": str(recovered),
        "valid": recovered == h,
    }


def elgamal_sign(h: int) -> dict:
    x = secrets.randbelow(P - 2) + 1
    y = pow(G, x, P)
    # For the textbook signature, k needs an inverse modulo p-1.
    while True:
        k = secrets.randbelow(P - 2) + 1
        if math.gcd(k, P - 1) == 1:
            break
    r = pow(G, k, P)
    k_inverse = pow(k, -1, P - 1)
    s = ((h - x * r) * k_inverse) % (P - 1)
    left = pow(G, h, P)
    right = pow(y, r, P) * pow(r, s, P) % P
    assert left == right
    return {
        "p": str(P), "p_bits": P.bit_length(), "g": G,
        "x": str(x), "y": str(y), "k": str(k),
        "gcd_k_p_minus_1": math.gcd(k, P - 1), "k_inverse": str(k_inverse),
        "r": str(r), "s": str(s),
        "verification_left": str(left), "verification_right": str(right),
        "valid": left == right,
    }


def generate() -> dict:
    data = MESSAGE_FILE.read_bytes()
    digest = haval256_4(data)
    h = int.from_bytes(digest, "big")
    return {
        "student_number": STUDENT_NUMBER, "hash_index": HASH_INDEX,
        "message_file": "lab2/plaintext_v23.txt", "message_bytes": len(data),
        "message_sha256": hashlib.sha256(data).hexdigest(),
        "hash_algorithm": "HAVAL-256/4", "hash_hex": digest.hex(),
        "hash_decimal": str(h), "rsa": rsa_sign(h), "elgamal": elgamal_sign(h),
    }


def verify(results: dict, data: bytes) -> bool:
    h = int.from_bytes(haval256_4(data), "big")
    rsa_data = results["rsa"]
    elgamal_data = results["elgamal"]
    n, e, signature = (int(rsa_data[key]) for key in ("n", "e", "signature"))
    p, g, y, r, s = (int(elgamal_data[key]) for key in ("p", "g", "y", "r", "s"))
    return (
        n.bit_length() >= 3072
        and pow(signature, e, n) == h
        and pow(g, h, p) == pow(y, r, p) * pow(r, s, p) % p
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("generate", "verify"))
    parser.add_argument("--results", type=Path, default=HERE / "results.json")
    parser.add_argument("--message", type=Path, default=MESSAGE_FILE)
    args = parser.parse_args()
    if args.action == "generate":
        if args.message != MESSAGE_FILE:
            parser.error("generation uses the exact lab 2 message only")
        output = generate()
        args.results.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
        print("Saved", args.results)
        print("HAVAL-256/4:", output["hash_hex"])
        print("RSA valid:", output["rsa"]["valid"])
        print("ElGamal valid:", output["elgamal"]["valid"])
    else:
        output = json.loads(args.results.read_text(encoding="utf-8"))
        valid = verify(output, args.message.read_bytes())
        print("Both signatures valid:", valid)
        if not valid:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
