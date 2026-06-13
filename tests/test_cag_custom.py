import tempfile
import unittest
from pathlib import Path

from backend.cag import apply_context
from backend.context_store import ContextStore


class CustomCagTest(unittest.TestCase):
    def test_context_store_saves_and_retrieves_context(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            memory_path = Path(temp_dir) / "context_memory.json"
            store = ContextStore(memory_path)

            saved = store.save(
                user_id="student",
                key="audience",
                value="explicar de forma sencilla",
            )

            context = store.list_for_user("student")

            self.assertTrue(saved)
            self.assertIn(
                {"key": "audience", "value": "explicar de forma sencilla"},
                context,
            )

    def test_apply_context_adds_context_to_answer(self):
        base_answer = "CAG permite mejorar respuestas usando contexto."
        context_items = [
            {"key": "audience", "value": "explicar como principiante"}
        ]

        answer, context_used = apply_context(
            user_id="student",
            question="Que es CAG?",
            base_answer=base_answer,
            context_items=context_items,
        )

        self.assertIn("principiante", answer.lower())
        self.assertIn("audience", context_used)


if __name__ == "__main__":
    unittest.main()