import unittest

from des_pc1 import PC1, key_bytes, pc1


class PC1Tests(unittest.TestCase):
    def test_fips_example_key(self):
        raw = bytes.fromhex("133457799BBCDFF1")
        self.assertEqual(f"{int(pc1(raw), 2):014X}", "F0CCAAF556678F")

    def test_parity_bits_do_not_change_result(self):
        raw = b"SECUR123"
        changed = bytes(byte ^ 1 for byte in raw)
        self.assertEqual(pc1(raw), pc1(changed))
        self.assertEqual(len(pc1(raw)), 56)
        self.assertEqual(len({position for row in PC1 for position in row}), 56)

    def test_input_validation(self):
        for text in ("short", "nouă12345", "ABCDEFG\n"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                key_bytes(text)


if __name__ == "__main__":
    unittest.main()
