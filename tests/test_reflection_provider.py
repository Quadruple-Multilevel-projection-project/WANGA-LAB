import json
import unittest
from unittest.mock import patch

from semantic180.reflection_provider import OpenAICompatibleReflectionEngine, ReflectionProviderError


class FakeResponse:
    def __init__(self, body):
        self.body = body
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return False
    def read(self):
        return self.body.encode("utf-8")


class ReflectionProviderTests(unittest.TestCase):
    @patch("semantic180.reflection_provider.urlopen")
    def test_provider_posts_contract_and_parses_json(self, mocked_urlopen):
        expected = {"completion_status": "PARTIAL"}
        body = {"choices": [{"message": {"content": json.dumps(expected)}}]}
        mocked_urlopen.return_value = FakeResponse(json.dumps(body))
        engine = OpenAICompatibleReflectionEngine("https://example.test/v1", "test-model")
        result = engine({"task": "perform_source_bounded_recursive_self_cognition"})
        self.assertEqual(result, expected)
        request = mocked_urlopen.call_args.args[0]
        self.assertEqual(request.full_url, "https://example.test/v1/chat/completions")
        sent = json.loads(request.data.decode("utf-8"))
        self.assertEqual(sent["model"], "test-model")
        self.assertEqual(sent["temperature"], 0)

    def test_provider_rejects_non_json_completion(self):
        body = {"choices": [{"message": {"content": "not json"}}]}
        with patch("semantic180.reflection_provider.urlopen", return_value=FakeResponse(json.dumps(body))):
            engine = OpenAICompatibleReflectionEngine("https://example.test/v1", "test-model")
            with self.assertRaises(ReflectionProviderError):
                engine({"task": "test"})


if __name__ == "__main__":
    unittest.main()
