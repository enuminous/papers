import unittest
from voynich002_identifiability import decode


class IdentifiabilityTests(unittest.TestCase):
    def test_distinct_latent_semantics_can_fit_same_surface_stream(self):
        stream = ["qo", "chedy", "dain", "qo", "dain"]
        a = {"qo": "WATER", "chedy": "HEAT", "dain": "PLANT"}
        b = {"qo": "KING", "chedy": "BENEATH", "dain": "STAR"}
        self.assertEqual(len(decode(stream, a)), len(stream))
        self.assertEqual(len(decode(stream, b)), len(stream))
        self.assertNotEqual(decode(stream, a), decode(stream, b))

    def test_both_codebooks_reencode_to_same_observations(self):
        stream = ["qo", "chedy", "dain"]
        for mapping in (
            {"qo": "WATER", "chedy": "HEAT", "dain": "PLANT"},
            {"qo": "KING", "chedy": "BENEATH", "dain": "STAR"},
        ):
            inverse = {value: key for key, value in mapping.items()}
            self.assertEqual([inverse[x] for x in decode(stream, mapping)], stream)


if __name__ == "__main__":
    unittest.main()
