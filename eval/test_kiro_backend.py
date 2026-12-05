"""Unit tests for the Kiro backend in eval/run.py. Run: cd eval && python3 -m unittest test_kiro_backend"""
import json
import subprocess
import unittest
from unittest import mock

from run import HARNESS_NOTE, build_kiro_prompt, build_messages, kiro_with_retry, parse_kiro_stream, run_kiro

TASK = {'id': 't1', 'prompt': 'What is 2 + 2? End with `Final answer: <number>`'}
SKILL = 'SKILL BODY: check the premise first.'
LITE = 'LITE BODY: be brief.'


def line(obj):
    return json.dumps(obj)


class BuildKiroPromptTest(unittest.TestCase):
    def test_baseline_is_task_prompt_only(self):
        prompt = build_kiro_prompt('baseline', TASK, SKILL, LITE)
        self.assertEqual(prompt, build_messages('baseline', TASK, SKILL)[0]['content'])
        self.assertEqual(prompt, TASK['prompt'])
        self.assertNotIn(SKILL, prompt)

    def test_cot_matches_user_content_with_suffix_once(self):
        prompt = build_kiro_prompt('cot', TASK, SKILL, LITE)
        self.assertEqual(prompt, build_messages('cot', TASK, SKILL)[0]['content'])
        self.assertEqual(prompt, TASK['prompt'] + '\n\nThink step by step before answering.')
        self.assertNotIn(SKILL, prompt)

    def test_think_twice_has_note_skill_and_task(self):
        prompt = build_kiro_prompt('think-twice', TASK, SKILL, LITE)
        self.assertEqual(prompt, HARNESS_NOTE + '\n\n' + SKILL + '\n\n---\n\nTask:\n' + TASK['prompt'])
        self.assertIn(SKILL, prompt)
        self.assertIn(TASK['prompt'], prompt)
        self.assertNotIn(LITE, prompt)

    def test_think_twice_lite_uses_only_lite_text(self):
        prompt = build_kiro_prompt('think-twice-lite', TASK, SKILL, LITE)
        self.assertEqual(prompt, HARNESS_NOTE + '\n\n' + LITE + '\n\n---\n\nTask:\n' + TASK['prompt'])
        self.assertNotIn(SKILL, prompt)

    def test_think_twice_lite_without_lite_text_raises(self):
        with self.assertRaises(ValueError):
            build_kiro_prompt('think-twice-lite', TASK, SKILL, None)

    def test_unknown_condition_raises(self):
        with self.assertRaises(ValueError):
            build_kiro_prompt('nope', TASK, SKILL, LITE)


class ParseKiroStreamTest(unittest.TestCase):
    SAMPLE = '\n'.join([
        line({'type': 'sessionUpdate', 'data': {'update': {'sessionUpdate': 'agent_message_chunk',
                                                           'content': {'text': 'thinking...'}}}}),
        line({'type': 'metadata', 'data': {'meteringUsage': [{'value': 0.42, 'unit': 'credits'}],
                                           'contextUsagePercentage': 3.5, 'turnDurationMs': 1234}}),
        line({'type': 'runFinished', 'data': {'status': 'success',
                                              'finalText': 'Reasoning.\nFinal answer: 4'}}),
    ])

    def test_runfinished_and_metadata(self):
        parsed = parse_kiro_stream(self.SAMPLE)
        self.assertEqual(parsed, {'text': 'Reasoning.\nFinal answer: 4', 'status': 'success',
                                  'credits': 0.42, 'context_tokens_est': 35000, 'turn_ms': 1234})

    def test_chunk_fallback_when_no_final_text(self):
        stream = '\n'.join([
            line({'type': 'sessionUpdate', 'data': {'update': {'sessionUpdate': 'agent_message_chunk',
                                                               'content': {'text': 'Final '}}}}),
            line({'type': 'sessionUpdate', 'data': {'update': {'sessionUpdate': 'agent_message_chunk',
                                                               'content': {'text': 'answer: 4'}}}}),
            line({'type': 'runFinished', 'data': {'status': 'success'}}),
        ])
        parsed = parse_kiro_stream(stream)
        self.assertEqual(parsed['text'], 'Final answer: 4')
        self.assertEqual(parsed['status'], 'success')
        self.assertIsNone(parsed['credits'])
        self.assertIsNone(parsed['context_tokens_est'])
        self.assertIsNone(parsed['turn_ms'])

    def test_invalid_lines_are_skipped(self):
        stream = 'not json\n' + self.SAMPLE + '\n\n{broken'
        self.assertEqual(parse_kiro_stream(stream)['text'], 'Reasoning.\nFinal answer: 4')

    def test_empty_stream(self):
        parsed = parse_kiro_stream('')
        self.assertEqual(parsed['text'], '')
        self.assertIsNone(parsed['status'])


class KiroTimeoutRetryTest(unittest.TestCase):
    def test_run_kiro_passes_timeout_to_subprocess(self):
        ok = subprocess.CompletedProcess(args=[], returncode=0, stdout='out', stderr='')
        with mock.patch('run.subprocess.run', return_value=ok) as run_mock:
            self.assertEqual(run_kiro('kiro-cli', 'm', 'p', timeout=42.5), 'out')
        self.assertEqual(run_mock.call_args.kwargs['timeout'], 42.5)

    def test_kiro_with_retry_makes_one_attempt_plus_retries_with_timeout(self):
        with mock.patch('run.run_kiro', side_effect=RuntimeError('boom')) as run_mock, \
                mock.patch('run.time.sleep'):
            with self.assertRaises(RuntimeError):
                kiro_with_retry('kiro-cli', 'm', 'p', timeout=7, retries=3)
        self.assertEqual(run_mock.call_count, 4)
        for call in run_mock.call_args_list:
            self.assertEqual(call.kwargs['timeout'], 7)


if __name__ == '__main__':
    unittest.main()
