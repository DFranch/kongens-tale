import unittest

from kongens_tale.settlement import accepted_forms, count_occurrences, is_said, tokenize

TEXT = ("Krigen i Europa fylder. Vi tænker på Grønland og på grønlandske familier. "
        "Danmarks fremtid, Danmark og rigsfællesskabet. Den grønne omstilling. "
        "Tak til Royal Run. Nytåret er her. PISA-undersøgelsen kom. Gud bevare Danmark.")
TOK = tokenize(TEXT)


def forms(sel):
    return {" ".join(f) for f in accepted_forms(sel)}


class AcceptedForms(unittest.TestCase):
    def test_suffix_notation(self):
        self.assertEqual(forms("Krig/-en"), {"krig", "krigen"})
        self.assertEqual(forms("DANMARK/-S"), {"danmark", "danmarks"})
        self.assertEqual(forms("TAK/-KE"), {"tak", "takke"})

    def test_overlapping_suffix(self):
        self.assertEqual(forms("Abdicere/-er"), {"abdicere", "abdicerer"})
        self.assertEqual(forms("Glæde/-r"), {"glæde", "glæder"})

    def test_suffix_with_shared_tail(self):
        self.assertEqual(forms("Grøn/-ne omstilling"), {"grøn omstilling", "grønne omstilling"})

    def test_full_alternatives(self):
        self.assertEqual(forms("Krig / Krigen"), {"krig", "krigen"})
        self.assertEqual(forms("Soldat/Soldater"), {"soldat", "soldater"})
        self.assertEqual(forms("Baltikum/De baltiske lande"), {"baltikum", "de baltiske lande"})

    def test_parentheses(self):
        self.assertEqual(forms("Folk(et)"), {"folk", "folket"})

    def test_plain(self):
        self.assertEqual(forms("Dronning Mary"), {"dronning mary"})


class Matching(unittest.TestCase):
    def test_listed_form_counts(self):
        self.assertTrue(is_said("Krig/-en", TOK))

    def test_unlisted_inflection_does_not_count(self):
        self.assertFalse(is_said("Krig", TOK))
        self.assertFalse(is_said("Nytår", TOK))

    def test_compound_does_not_count(self):
        self.assertFalse(is_said("Fællesskab/-et", TOK))
        self.assertTrue(is_said("Rigsfællesskab/-et", TOK))

    def test_derived_word_does_not_count(self):
        self.assertEqual(count_occurrences("Grønland", TOK), 1)

    def test_genitive_only_when_listed(self):
        self.assertEqual(count_occurrences("Danmark", TOK), 2)
        self.assertEqual(count_occurrences("DANMARK/-S", TOK), 3)

    def test_phrases(self):
        self.assertTrue(is_said("Royal Run", TOK))
        self.assertTrue(is_said("Grøn/-ne omstilling", TOK))
        self.assertTrue(is_said("Gud bevare Danmark", TOK))
        self.assertFalse(is_said("Run Royal", TOK))

    def test_hyphenated_word_is_one_word(self):
        self.assertTrue(is_said("PISA-undersøgelse/-n", TOK))
        self.assertFalse(is_said("PISA", TOK))


if __name__ == "__main__":
    unittest.main()
