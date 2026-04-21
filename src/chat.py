from src.search import search
from src.utils import build_prompt, get_llm


def run_chat():
    llm = get_llm()
    print("Chat iniciado. Digite 'exit' ou 'quit' para sair.\n")
    while True:
        try:
            question = input("PERGUNTA: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nEncerrando.")
            break

        if question.lower() in ("exit", "quit"):
            print("Encerrando.")
            break

        if not question:
            continue

        chunks = search(question)
        prompt = build_prompt(chunks, question)
        response = llm.invoke(prompt)
        print(f"RESPOSTA: {response.content}\n")


if __name__ == "__main__":
    run_chat()
