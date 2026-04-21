import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.utils import build_prompt


def test_build_prompt_includes_context_and_question():
    chunks = ["Bitcoin é uma moeda digital.", "Satoshi Nakamoto criou o Bitcoin."]
    question = "Quem criou o Bitcoin?"
    result = build_prompt(chunks, question)
    assert "Bitcoin é uma moeda digital." in result
    assert "Satoshi Nakamoto criou o Bitcoin." in result
    assert "Quem criou o Bitcoin?" in result


def test_build_prompt_includes_rules_section():
    chunks = ["Algum contexto aqui."]
    question = "Qual é a capital da França?"
    result = build_prompt(chunks, question)
    assert "REGRAS:" in result
    assert "CONTEXTO:" in result
    assert "PERGUNTA DO USUÁRIO:" in result


def test_build_prompt_concatenates_chunks_with_newline():
    chunks = ["Primeiro chunk.", "Segundo chunk."]
    question = "Teste?"
    result = build_prompt(chunks, question)
    assert "Primeiro chunk.\nSegundo chunk." in result
