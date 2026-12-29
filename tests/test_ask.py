from types import SimpleNamespace

from app import ask as ask_module


def test_main_reuses_chat_for_follow_up_questions(monkeypatch, capsys):
    class FakeChat:
        def __init__(self):
            self.questions = []

        def send_message(self, question):
            self.questions.append(question)
            return SimpleNamespace(text=f"answer to {question}", usage_metadata=None)

    class FakeClient:
        def __init__(self):
            self.chat = FakeChat()
            self.created_models = []
            self.chats = self

        def create(self, *, model):
            self.created_models.append(model)
            return self.chat

    client = FakeClient()
    questions = iter(["follow-up", ""])
    monkeypatch.setattr(ask_module.genai, "Client", lambda **kwargs: client)
    monkeypatch.setattr(ask_module, "get_api_key", lambda: "test-key")
    monkeypatch.setattr("sys.argv", ["app.ask", "first question"])
    monkeypatch.setattr("builtins.input", lambda _: next(questions))

    ask_module.main()

    assert client.created_models == [ask_module.MODEL]
    assert client.chat.questions == ["first question", "follow-up"]
    assert "answer to follow-up" in capsys.readouterr().out
