import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from src.search import search
from src.utils import build_prompt, get_llm

FALLBACK = "Não tenho informações necessárias para responder sua pergunta."


@pytest.mark.integration
def test_search_returns_bitcoin_chunks():
    results = search("O que é Bitcoin?", k=3)
    assert isinstance(results, list)
    assert len(results) > 0
    assert all(isinstance(r, str) for r in results)
    assert all(len(r) > 0 for r in results)


@pytest.mark.integration
def test_full_pipeline_in_context_question():
    question = "O que é Bitcoin?"
    chunks = search(question, k=10)
    prompt = build_prompt(chunks, question)
    llm = get_llm()
    response = llm.invoke(prompt)
    assert FALLBACK not in response.content


@pytest.mark.integration
def test_full_pipeline_out_of_context_question():
    question = "Qual é a capital da França?"
    chunks = search(question, k=10)
    prompt = build_prompt(chunks, question)
    llm = get_llm()
    response = llm.invoke(prompt)
    assert FALLBACK in response.content
