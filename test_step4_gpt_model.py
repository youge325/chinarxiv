import unittest

from step4_gpt_model import GPTModelCaller


class GPTModelCallerEndpointTests(unittest.TestCase):
    def test_appends_chat_completions_to_v1_base_url(self):
        caller = GPTModelCaller(
            api_key="test-key",
            base_url="https://api.example.com/v1",
            model="test-model",
        )

        self.assertEqual(
            "https://api.example.com/v1/chat/completions",
            caller.endpoint,
        )

    def test_appends_chat_completions_to_v4_base_url(self):
        caller = GPTModelCaller(
            api_key="test-key",
            base_url="https://api.example.com/api/paas/v4",
            model="test-model",
        )

        self.assertEqual(
            "https://api.example.com/api/paas/v4/chat/completions",
            caller.endpoint,
        )

    def test_trailing_slash_does_not_create_double_slash(self):
        caller = GPTModelCaller(
            api_key="test-key",
            base_url="https://api.example.com/v1/",
            model="test-model",
        )

        self.assertEqual(
            "https://api.example.com/v1/chat/completions",
            caller.endpoint,
        )

    def test_endpoint_does_not_infer_version_from_provider(self):
        caller = GPTModelCaller(
            api_key="test-key",
            base_url="https://open.bigmodel.cn/custom-version",
            model="glm-test",
        )

        self.assertEqual(
            "https://open.bigmodel.cn/custom-version/chat/completions",
            caller.endpoint,
        )


if __name__ == "__main__":
    unittest.main()
