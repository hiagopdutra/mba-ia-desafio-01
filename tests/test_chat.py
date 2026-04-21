import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from unittest.mock import patch, MagicMock
from io import StringIO
from src.chat import run_chat


def test_chat_prints_resposta(capsys):
    mock_llm = MagicMock()
    mock_llm.invoke.return_value.content = "Bitcoin é uma moeda digital descentralizada."

    with patch("src.chat.search", return_value=["Bitcoin é descentralizado."]), \
         patch("src.chat.get_llm", return_value=mock_llm), \
         patch("builtins.input", side_effect=["O que é Bitcoin?", "exit"]):
        run_chat()

    captured = capsys.readouterr()
    assert "RESPOSTA:" in captured.out
    assert "Bitcoin é uma moeda digital descentralizada." in captured.out


def test_chat_exits_on_quit(capsys):
    mock_llm = MagicMock()
    with patch("src.chat.get_llm", return_value=mock_llm), \
         patch("builtins.input", side_effect=["quit"]):
        run_chat()

    captured = capsys.readouterr()
    assert "Encerrando" in captured.out
