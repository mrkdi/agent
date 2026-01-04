import unittest

from longraph_demon.graph import build_app


class TestGraph(unittest.TestCase):
    def test_invoke_returns_messages(self):
        app = build_app()
        result = app.invoke({"messages": []})
        self.assertEqual(
            result["messages"],
            ["你好，我是LangGraph示例。", "你想让我帮你做什么？"],
        )


if __name__ == "__main__":
    unittest.main()
