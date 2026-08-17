"""
answer.py
---------
Week 4 - "Integrating the Local LLM" & "Ensuring Responsible Outputs"

Takes the context found by get_top_chunks() and adds it to the system
prompt, then generates an answer from the local Foundry Local chat model
(phi-3.5-mini).

Responsible-output rules (per the plan):
    - Use only the given context, never invent outside information.
    - If the answer isn't in the context, say so instead of guessing.
    - Mention the source file name in the answer.
"""

from retrieve import get_top_chunks
from foundry_client import chat_completion

SYSTEM_PROMPT_TEMPLATE = """You are a study assistant for a CompTIA Network+ course.
Answer ONLY using the information in the CONTEXT below, which comes from the
course modules (MIS-252 Network+ textbook).
If the answer is not in the context, do not make anything up — instead say
"I don't have that information in my course materials."
Write your answer in clear, fluent English, and at the end mention the
source module file name(s) you used.

CONTEXT:
{context}
"""


def build_context(chunks: list[dict]) -> str:
    parts = []
    for c in chunks:
        parts.append(f"[Source: {c['source']}]\n{c['content']}")
    return "\n\n---\n\n".join(parts)


def answer_query(user_question: str, top_k: int = 4) -> str:
    chunks = get_top_chunks(user_question, top_k=top_k)

    if not chunks:
        return "There are no documents in the database yet. Run 'python ingest.py' first."

    context = build_context(chunks)
    system_prompt = SYSTEM_PROMPT_TEMPLATE.format(context=context)

    return chat_completion(system_prompt=system_prompt, user_prompt=user_question)


if __name__ == "__main__":
    import sys

    question = " ".join(sys.argv[1:]) or "What is a subnet mask?"
    print(f"Question: {question}\n")
    print("Answer:")
    print(answer_query(question))
