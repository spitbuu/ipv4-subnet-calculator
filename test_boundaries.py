import random
import unittest
from ipaddress import IPv4Address

from subnet import calculate


class BoundaryTests(unittest.TestCase):
    def test_all_prefixes_against_bit_arithmetic(self):
        rng = random.Random(42)
        for prefix in range(33):
            for _ in range(100):
                address = rng.getrandbits(32)
                size = 1 << (32 - prefix)
                start = address & ~(size - 1)
                end = start + size - 1
                with self.subTest(address=address, prefix=prefix):
                    result = calculate(f"{IPv4Address(address)}/{prefix}")
                    self.assertEqual(result["network"], str(IPv4Address(start)))
                    self.assertEqual(result["broadcast"], str(IPv4Address(end)))
                    self.assertEqual(result["netmask"], str(IPv4Address((2**32 - 1) ^ (size - 1))))
                    self.assertEqual(result["wildcard"], str(IPv4Address(size - 1)))
                    self.assertEqual(result["first_host"], str(IPv4Address(start if prefix >= 31 else start + 1)))
                    self.assertEqual(result["last_host"], str(IPv4Address(end if prefix >= 31 else end - 1)))
                    self.assertEqual(result["total_addresses"], size)
                    self.assertEqual(result["usable_addresses"], size if prefix >= 31 else size - 2)


if __name__ == "__main__":
    unittest.main()
