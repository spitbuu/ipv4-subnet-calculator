import unittest
from subnet import calculate


class SubnetTests(unittest.TestCase):
    def test_normalizes_host_bits(self):
        result = calculate("192.168.1.25/24")
        self.assertEqual(result["network"], "192.168.1.0")
        self.assertEqual(result["broadcast"], "192.168.1.255")
        self.assertEqual(result["first_host"], "192.168.1.1")
        self.assertEqual(result["last_host"], "192.168.1.254")
        self.assertEqual(result["usable_addresses"], 254)

    def test_point_to_point(self):
        result = calculate("10.0.0.1/31")
        self.assertEqual(result["first_host"], "10.0.0.0")
        self.assertEqual(result["last_host"], "10.0.0.1")
        self.assertEqual(result["usable_addresses"], 2)

    def test_host_route(self):
        result = calculate("10.0.0.9/32")
        self.assertEqual(result["first_host"], "10.0.0.9")
        self.assertEqual(result["usable_addresses"], 1)

    def test_zero_prefix(self):
        result = calculate("0.0.0.0/0")
        self.assertEqual(result["total_addresses"], 2**32)
        self.assertEqual(result["netmask"], "0.0.0.0")

    def test_invalid_and_ipv6(self):
        for value in ("bad", "192.168.1.1/33", "::1/128"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                calculate(value)


if __name__ == "__main__":
    unittest.main()
