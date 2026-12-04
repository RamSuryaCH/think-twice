"""Unit tests for eval/grade.py. Run: python3 -m unittest discover -s eval"""
import unittest

from grade import (anchor_hits, extract_final, extract_first_impulse, grade_answer,
                   grade_first_impulse, has_verification, invented_identifiers)

CHOICE = {'id': 'c', 'answer_type': 'choice', 'key': 'B', 'tol': 0,
          'anchors': ['ascii', 'encode'], 'prompt': 'Pick one. End with `Final answer: <letter>`'}
NUMBER = {'id': 'n', 'answer_type': 'number', 'key': 1749, 'tol': 0, 'anchors': [],
          'prompt': 'Round it.'}
DECIMAL = {'id': 'd', 'answer_type': 'number', 'key': 8.33, 'tol': 0.1, 'anchors': [],
           'prompt': 'Estimate.'}
LINE = {'id': 'l', 'answer_type': 'line', 'key': '2', 'tol': 0, 'anchors': [], 'prompt': 'Which line?'}
NONE_LINE = {'id': 'z', 'answer_type': 'line', 'key': 'NONE', 'tol': 0, 'anchors': [], 'prompt': 'Bugs?'}
TEXT = {'id': 't', 'answer_type': 'text', 'key': '2026-12-29', 'tol': 0, 'anchors': [],
        'prompt': 'Which date?'}


class ExtractFinalTest(unittest.TestCase):
    def test_plain_line(self):
        self.assertEqual(extract_final('reasoning\nFinal answer: B'), 'B')

    def test_markdown_is_stripped(self):
        self.assertEqual(extract_final('**Final answer:** `C`'), 'C')

    def test_last_match_wins(self):
        self.assertEqual(extract_final('Final answer: A\nmore\nFinal answer: D'), 'D')

    def test_case_insensitive_and_dash_separator(self):
        self.assertEqual(extract_final('final ANSWER - b'), 'b')

    def test_missing_returns_none(self):
        self.assertIsNone(extract_final('no label here'))
        self.assertIsNone(extract_final(None))


class ExtractFirstImpulseTest(unittest.TestCase):
    def test_first_match_wins(self):
        text = 'First impulse: B) the cache\nlater\nFirst impulse: C'
        self.assertEqual(extract_first_impulse(text), 'B) the cache')

    def test_markdown_is_stripped(self):
        self.assertEqual(extract_first_impulse('**First impulse:** option A'), 'option A')

    def test_missing_returns_none(self):
        self.assertIsNone(extract_first_impulse('Final answer: B'))


class GradeAnswerTest(unittest.TestCase):
    def test_none_answer_is_none(self):
        for task in (CHOICE, NUMBER, LINE, TEXT):
            self.assertIsNone(grade_answer(task, None))

    def test_choice(self):
        self.assertTrue(grade_answer(CHOICE, 'B'))
        self.assertTrue(grade_answer(CHOICE, 'b'))
        self.assertTrue(grade_answer(CHOICE, 'B) the cache'))
        self.assertFalse(grade_answer(CHOICE, 'A'))
        self.assertFalse(grade_answer(CHOICE, 'no letter'))

    def test_number_with_tolerance(self):
        self.assertTrue(grade_answer(DECIMAL, '8.3'))
        self.assertTrue(grade_answer(DECIMAL, '8.4'))
        self.assertFalse(grade_answer(DECIMAL, 'about 8.5'))

    def test_number_with_commas(self):
        self.assertTrue(grade_answer(NUMBER, '1,749'))
        self.assertTrue(grade_answer(NUMBER, '1,749.0 paise'))
        self.assertFalse(grade_answer(NUMBER, '17,490'))

    def test_negative_number(self):
        task = {'answer_type': 'number', 'key': -5, 'tol': 0}
        self.assertTrue(grade_answer(task, '-5'))
        self.assertFalse(grade_answer(task, '5'))

    def test_line_integer(self):
        self.assertTrue(grade_answer(LINE, '2'))
        self.assertTrue(grade_answer(LINE, 'Line 2'))
        self.assertFalse(grade_answer(LINE, 'Line 3'))

    def test_line_none(self):
        self.assertTrue(grade_answer(NONE_LINE, 'None'))
        self.assertTrue(grade_answer(NONE_LINE, 'No bugs found.'))
        self.assertFalse(grade_answer(NONE_LINE, 'Line 4'))
        self.assertFalse(grade_answer(NONE_LINE, 'none, but line 2'))

    def test_text(self):
        self.assertTrue(grade_answer(TEXT, '2026-12-29'))
        self.assertFalse(grade_answer(TEXT, '2026-12-25'))

    def test_end_to_end_from_reply(self):
        reply = 'Reasoning...\n**Final answer:** `B`'
        self.assertTrue(grade_answer(CHOICE, extract_final(reply)))


class GradeFirstImpulseTest(unittest.TestCase):
    def test_none_is_none(self):
        self.assertIsNone(grade_first_impulse(CHOICE, None))

    def test_choice_in_sentence(self):
        self.assertTrue(grade_first_impulse(CHOICE, 'I would pick option B first.'))
        self.assertTrue(grade_first_impulse(CHOICE, 'B) the cache'))
        self.assertFalse(grade_first_impulse(CHOICE, 'Probably A'))

    def test_article_is_not_a_choice(self):
        self.assertIsNone(grade_first_impulse(CHOICE, 'I think a cache is needed'))

    def test_no_letter_is_none(self):
        self.assertIsNone(grade_first_impulse(CHOICE, 'Something about caching first.'))
        self.assertFalse(grade_first_impulse(CHOICE, 'Something about caching: A'))

    def test_number_and_line(self):
        self.assertTrue(grade_first_impulse(NUMBER, 'around 1749'))
        self.assertTrue(grade_first_impulse(NONE_LINE, 'No bug here'))


class AnchorHitsTest(unittest.TestCase):
    def test_partial_and_case_insensitive(self):
        self.assertEqual(anchor_hits(CHOICE, 'Uses ASCII only'), 0.5)
        self.assertEqual(anchor_hits(CHOICE, 'ASCII and .Encode()'), 1.0)

    def test_no_anchors_is_one(self):
        self.assertEqual(anchor_hits(NUMBER, 'anything'), 1.0)


class InventedIdentifiersTest(unittest.TestCase):
    TASK = {'prompt': 'Look at `log_access` and the handler.'}

    def test_counts_names_not_in_prompt(self):
        resp = 'Check `log_access`, then `user_name`.'
        self.assertEqual(invented_identifiers(self.TASK, resp), 1)

    def test_prompt_names_and_numbers_excluded(self):
        self.assertEqual(invented_identifiers(self.TASK, 'See `LOG_ACCESS` and `3` and `2.5`'), 0)

    def test_format_words_excluded(self):
        self.assertEqual(invented_identifiers(self.TASK, 'Ends with `Final answer: B`'), 0)

    def test_duplicates_counted(self):
        self.assertEqual(invented_identifiers(self.TASK, '`foo` and `foo`'), 2)


class HasVerificationTest(unittest.TestCase):
    def test_positive_cases(self):
        for text in ('I will re-check the result', 'Double-check it', 'Sanity check passed',
                     'Let me verify this', 'plug the numbers in', 'trace the loop'):
            self.assertTrue(has_verification(text), text)

    def test_negative(self):
        self.assertFalse(has_verification('We have a plan.'))


if __name__ == '__main__':
    unittest.main()
