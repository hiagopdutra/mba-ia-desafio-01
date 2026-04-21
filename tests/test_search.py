import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from unittest.mock import patch, MagicMock
from src.search import search


def test_search_returns_list_of_strings():
    mock_doc = MagicMock()
    mock_doc.page_content = "Bitcoin é descentralizado."
    mock_store = MagicMock()
    mock_store.similarity_search_with_score.return_value = [(mock_doc, 0.9)]

    with patch("src.search.get_vector_store", return_value=mock_store):
        results = search("O que é Bitcoin?", k=1)

    assert isinstance(results, list)
    assert results[0] == "Bitcoin é descentralizado."
    mock_store.similarity_search_with_score.assert_called_once_with("O que é Bitcoin?", k=1)


def test_search_default_k_is_10():
    mock_doc = MagicMock()
    mock_doc.page_content = "Algum conteúdo."
    mock_store = MagicMock()
    mock_store.similarity_search_with_score.return_value = [(mock_doc, 0.8)]

    with patch("src.search.get_vector_store", return_value=mock_store):
        search("pergunta qualquer")

    mock_store.similarity_search_with_score.assert_called_once_with("pergunta qualquer", k=10)
