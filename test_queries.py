"""
test_queries.py
----------------
Week 5 - "Functional Testing" & "Performance & Debugging"

Runs a fixed set of test questions through the RAG pipeline, measures
response time for each, and writes a Markdown report (TEST_RESULTS.md)
that documents what was asked and what came back.

This does NOT automatically grade correctness — a human still needs to
read each answer and mark it correct / incorrect / partially correct.
The script's job is to run everything once, time it, and lay results out
in a table you can annotate quickly.

Usage:
    python test_queries.py
"""

import time
from datetime import datetime

from answer import answer_query
from db import init_db, count_chunks

# --------------------------------------------------------------------------
# Test set. Edit this list freely — add your own course-specific questions.
#
# category:
#   "answerable"   -> should be answered correctly from the course modules
#   "unanswerable"  -> should trigger the "I don't have that information..."
#                      fallback (nothing in the 12 modules covers this)
#   "edge_case"     -> unusual input (empty, too broad, ambiguous, etc.)
# --------------------------------------------------------------------------
TEST_QUESTIONS = [
    # --- Answerable: should be covered by the Network+ modules ---
    ("What is a subnet mask?", "answerable"),
    ("What's the difference between TCP and UDP?", "answerable"),
    ("What are the 802.11 WLAN standards?", "answerable"),
    ("What is the purpose of a VLAN?", "answerable"),
    ("What is the difference between a router and a switch?", "answerable"),
    ("What is a DNS server used for?", "answerable"),
    ("What is the difference between single-mode and multi-mode fiber?", "answerable"),

    # --- Unanswerable: outside the scope of a Network+ textbook ---
    ("What is the capital of France?", "unanswerable"),
    ("What is today's weather in Istanbul?", "unanswerable"),
    ("Can you recommend a good pizza recipe?", "unanswerable"),

    # --- Edge cases ---
    ("network", "edge_case"),          # single vague word
    ("?", "edge_case"),                # near-empty input
    ("Tell me everything about networking.", "edge_case"),  # too broad
]


def run_tests():
    init_db()
    n_chunks = count_chunks()
    if n_chunks == 0:
        print("Database is empty. Run 'python main.py ingest' first.")
        return

    print(f"Database has {n_chunks} chunks. Running {len(TEST_QUESTIONS)} test questions...\n")

    results = []
    for question, category in TEST_QUESTIONS:
        print(f"  Asking [{category}]: {question}")
        start = time.time()
        try:
            answer = answer_query(question)
            error = None
        except Exception as exc:  # noqa: BLE001 - we want to record any failure
            answer = None
            error = str(exc)
        elapsed = time.time() - start

        results.append({
            "question": question,
            "category": category,
            "answer": answer,
            "error": error,
            "elapsed": elapsed,
        })
        print(f"    -> {elapsed:.1f}s\n")

    write_report(results, n_chunks)
    print("Done. See TEST_RESULTS.md for the full report.")


def write_report(results, n_chunks):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = []
    lines.append("# Test Results\n")
    lines.append(f"Generated: {timestamp}  \nDatabase size: {n_chunks} chunks\n")
    lines.append(
        "Fill in the **Correct?** column by hand after reading each answer "
        "(✅ correct / ⚠️ partially correct / ❌ incorrect).\n"
    )

    lines.append("| # | Category | Question | Time (s) | Correct? | Notes |")
    lines.append("|---|---|---|---|---|---|")
    for i, r in enumerate(results, 1):
        q = r["question"].replace("|", "\\|")
        lines.append(f"| {i} | {r['category']} | {q} | {r['elapsed']:.1f} | | |")

    lines.append("\n## Full Answers\n")
    for i, r in enumerate(results, 1):
        lines.append(f"### {i}. [{r['category']}] {r['question']}")
        lines.append(f"*Response time: {r['elapsed']:.1f}s*\n")
        if r["error"]:
            lines.append(f"**ERROR:** {r['error']}\n")
        else:
            lines.append(f"{r['answer']}\n")

    avg_time = sum(r["elapsed"] for r in results) / len(results)
    lines.append("## Summary\n")
    lines.append(f"- Total questions: {len(results)}")
    lines.append(f"- Average response time: {avg_time:.1f}s")
    lines.append(f"- Errors: {sum(1 for r in results if r['error'])}")

    with open("TEST_RESULTS.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    run_tests()