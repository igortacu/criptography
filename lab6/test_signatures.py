import json
import unittest
from pathlib import Path

from signatures import HASH_CLI, MESSAGE_FILE, haval256_4, verify

HERE = Path(__file__).resolve().parent


class SignatureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not HASH_CLI.is_file():
            raise RuntimeError("Run make in lab6 before the tests")
        cls.results = json.loads((HERE / "results.json").read_text(encoding="utf-8"))

    def test_haval_reference_vectors(self):
        self.assertEqual(
            haval256_4(b"").hex(),
            "c92b2e23091e80e375dadce26982482d197b1a2521be82da819f8ca2c579b99b",
        )
        self.assertEqual(
            haval256_4(b"a").hex(),
            "e686d2394a49b44d306ece295cf9021553221db132b36cc0ff5b593d39295899",
        )

    def test_saved_signatures_and_message(self):
        data = MESSAGE_FILE.read_bytes()
        self.assertEqual(len(data), self.results["message_bytes"])
        self.assertEqual(haval256_4(data).hex(), self.results["hash_hex"])
        self.assertEqual(int.from_bytes(haval256_4(data), "big"), int(self.results["hash_decimal"]))
        self.assertTrue(verify(self.results, data))

    def test_modified_message_rejected_by_both(self):
        data = bytearray(MESSAGE_FILE.read_bytes())
        data[0] ^= 1
        self.assertFalse(verify(self.results, bytes(data)))
        h = int.from_bytes(haval256_4(data), "big")
        r = self.results["rsa"]
        e = self.results["elgamal"]
        self.assertNotEqual(pow(int(r["signature"]), int(r["e"]), int(r["n"])), h)
        self.assertNotEqual(
            pow(int(e["g"]), h, int(e["p"])),
            pow(int(e["y"]), int(e["r"]), int(e["p"]))
            * pow(int(e["r"]), int(e["s"]), int(e["p"])) % int(e["p"]),
        )


if __name__ == "__main__":
    unittest.main()
