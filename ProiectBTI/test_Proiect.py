import unittest

from BTI_core import compute_crc8, validate_inputs, verify_crc8


class TestCRC8(unittest.TestCase):
    def test_validate_ok(self):
        length, bits = validate_inputs("8", "10110011")
        self.assertEqual(length, 8)
        self.assertEqual(bits, "10110011")

    def test_validate_wrong_length(self):
        with self.assertRaises(ValueError):
            validate_inputs("6", "10110011")

    def test_validate_invalid_chars(self):
        with self.assertRaises(ValueError):
            validate_inputs("4", "10a1")

    def test_compute_and_verify(self):
        res = compute_crc8("10110011")
        self.assertEqual(len(str(res["crc_bits"])), 8)
        self.assertTrue(verify_crc8(str(res["encoded"])))

    def test_zero_bits(self):
        res = compute_crc8("00000000")
        self.assertEqual(res["crc_bits"], "00000000")
        self.assertTrue(verify_crc8(str(res["encoded"])))
    def test_detect_corrupted_bit(self):
        res = compute_crc8("10110011")
        encoded = list(str(res["encoded"]))
        encoded[0] = "0" if encoded[0] == "1" else "1"
        self.assertFalse(verify_crc8("".join(encoded)))


if __name__ == "__main__":
    unittest.main()
