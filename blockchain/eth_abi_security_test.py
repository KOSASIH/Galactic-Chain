import unittest

from eth_abi import decode


class TestEthAbiSecurity(unittest.TestCase):
    def test_zero_sized_tuple_array_is_rejected(self):
        # Offset to a dynamic array followed by an attacker-controlled huge length.
        payload = bytes.fromhex("00" * 31 + "20" + "00" * 28 + "FFFFFFFF")

        with self.assertRaisesRegex(ValueError, "Zero-sized tuple"):
            decode(["()[]"], payload)


if __name__ == "__main__":
    unittest.main()
