import os
import unittest
from unittest import mock

import run


class ParseXaiResponseTest(unittest.TestCase):
    def test_output_text_shortcut(self):
        p = {'output_text': 'hi', 'output': [{'type': 'message', 'content': [
            {'type': 'output_text', 'text': 'ignored'}]}],
            'usage': {'input_tokens': 3, 'output_tokens': 5}}
        self.assertEqual(run.parse_xai_response(p),
                         {'text': 'hi', 'prompt_tokens': 3, 'completion_tokens': 5})

    def test_nested_output(self):
        p = {'output': [
            {'type': 'reasoning', 'content': [{'type': 'output_text', 'text': 'no'}]},
            {'type': 'message', 'content': [{'type': 'output_text', 'text': 'a'},
                                            {'type': 'refusal', 'text': 'x'},
                                            {'type': 'output_text', 'text': 'b'}]}],
            'usage': {'input_tokens': 1, 'output_tokens': 2}}
        r = run.parse_xai_response(p)
        self.assertEqual((r['text'], r['prompt_tokens'], r['completion_tokens']), ('ab', 1, 2))

    def test_empty(self):
        self.assertEqual(run.parse_xai_response({}),
                         {'text': '', 'prompt_tokens': None, 'completion_tokens': None})


class MissingKeyTest(unittest.TestCase):
    def test_missing_key_exits_before_request(self):
        env = {k: v for k, v in os.environ.items() if k != 'XAI_API_KEY'}
        with mock.patch.dict(os.environ, env, clear=True), \
                mock.patch('urllib.request.urlopen') as urlopen:
            with self.assertRaises(SystemExit) as cm:
                run.parse_args(['--backend', 'xai'])
        self.assertNotEqual(cm.exception.code, 0)
        urlopen.assert_not_called()


if __name__ == '__main__':
    unittest.main()
