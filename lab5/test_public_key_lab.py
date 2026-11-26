import json
import unittest
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from public_key_lab import G, P, Q, encode_ascii


DATA = json.loads(Path(__file__).with_name("results.json").read_text(encoding="utf-8"))


class PublicKeyLabTests(unittest.TestCase):
    def test_message_and_parameters(self):
        raw, m = encode_ascii("Tacu Igor")
        self.assertEqual(raw.hex().upper(), DATA["message_hex"])
        self.assertEqual(str(m), DATA["message_decimal"])
        self.assertEqual(P.bit_length(), 2048)
        self.assertEqual(P, int(DATA["group"]["p_decimal"]))
        self.assertEqual(Q, int(DATA["group"]["q_decimal"]))
        self.assertEqual(G, 2)
        self.assertTrue(hex(P).startswith("0xffffffffffffffffadf85458"))

    def test_rsa_sample(self):
        sample = DATA["rsa"]
        p, q = int(sample["p"]), int(sample["q"])
        n, phi = int(sample["n"]), int(sample["phi"])
        e, d, c = sample["e"], int(sample["d"]), int(sample["cipher"])
        m = int(DATA["message_decimal"])
        self.assertEqual(p * q, n)
        self.assertEqual((p - 1) * (q - 1), phi)
        self.assertEqual(n.bit_length(), 2048)
        self.assertEqual(e * d % phi, 1)
        self.assertEqual(pow(m, e, n), c)
        self.assertEqual(pow(c, d, n), m)

    def test_elgamal_sample(self):
        sample = DATA["elgamal"]
        x, k = int(sample["x"]), int(sample["k"])
        y, c1, c2 = int(sample["y"]), int(sample["c1"]), int(sample["c2"])
        shared, m = int(sample["shared"]), int(DATA["message_decimal"])
        self.assertEqual(pow(G, x, P), y)
        self.assertEqual(pow(G, k, P), c1)
        self.assertEqual(pow(y, k, P), shared)
        self.assertEqual(m * shared % P, c2)
        self.assertEqual(c2 * pow(pow(c1, x, P), -1, P) % P, m)

    def test_dh_aes_sample(self):
        sample = DATA["diffie_hellman_aes"]
        a, b = int(sample["a"]), int(sample["b"])
        public_a, public_b = int(sample["A"]), int(sample["B"])
        shared = int(sample["shared"])
        self.assertEqual(pow(G, a, P), public_a)
        self.assertEqual(pow(G, b, P), public_b)
        self.assertEqual(pow(public_b, a, P), shared)
        self.assertEqual(pow(public_a, b, P), shared)
        key = bytes.fromhex(sample["aes256_key_hex"])
        self.assertEqual(len(key), 32)
        plaintext = AESGCM(key).decrypt(bytes.fromhex(sample["nonce_hex"]),
                                        bytes.fromhex(sample["ciphertext_and_tag_hex"]), None)
        self.assertEqual(plaintext, b"Tacu Igor")


if __name__ == "__main__":
    unittest.main()
