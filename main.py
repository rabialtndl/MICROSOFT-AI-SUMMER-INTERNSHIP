"""
main.py
-------
Local RAG Q&A Assistant - CLI entry point (Plan Week 4, Option A: CLI)

Usage:
    python main.py ingest          -> processes sample_docs/ and writes to the database
    python main.py ask "question"  -> asks a single one-off question
    python main.py chat            -> starts an interactive Q&A loop
"""

import argparse
import sys

from ingest import run_ingestion
from answer import answer_query
from db import count_chunks, init_db


def cmd_ingest(args):
    print("Starting document ingestion...\n")
    run_ingestion(reset=not args.append)


def cmd_ask(args):
    question = " ".join(args.question)
    if not question:
        print('Please provide a question: python main.py ask "your question"')
        return
    print(f"Question: {question}\n")
    print("Answer:")
    print(answer_query(question))


def cmd_chat(args):
    init_db()
    if count_chunks() == 0:
        print("Warning: the database looks empty. Run 'python main.py ingest' first.\n")

    print("Local RAG Assistant - type 'q' or 'exit' to quit.\n")
    while True:
        try:
            question = input("Question> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break

        if question.lower() in {"q", "quit", "exit"}:
            print("Bye!")
            break
        if not question:
            continue

        answer = answer_query(question)
        print(f"\n{answer}\n")


def main():
    parser = argparse.ArgumentParser(description="Local RAG Q&A Assistant (Foundry Local)")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_ingest = subparsers.add_parser("ingest", help="process sample_docs/ and write to the database")
    p_ingest.add_argument("--append", action="store_true", help="append without clearing existing data")
    p_ingest.set_defaults(func=cmd_ingest)

    p_ask = subparsers.add_parser("ask", help="ask a single question")
    p_ask.add_argument("question", nargs="*", help="the question to ask")
    p_ask.set_defaults(func=cmd_ask)

    p_chat = subparsers.add_parser("chat", help="interactive Q&A loop")
    p_chat.set_defaults(func=cmd_chat)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    sys.exit(main() or 0)
