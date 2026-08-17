# Project Report: Local RAG Q&A Assistant — Network+ Study Edition

## 1. Problem Statement

Students studying for the CompTIA Network+ (N10-008) exam need a fast way
to look up concepts from a dense, 831-page textbook without scrolling
through a PDF. This assistant lets them ask a question in plain English
and get a grounded answer — with the source module named — using only
their own laptop, with no internet connection or cloud account required
after the one-time setup.

## 2. Key Features / Components

- **Retrieval-Augmented Generation (RAG):** retrieves the most relevant
  passages from the course material before generating an answer, instead
  of relying purely on the model's own (unreliable, unverifiable)
  knowledge.
- **Data source:** the full MIS-252 Network+ textbook, split into its 12
  native modules (Introduction to Networking through Performance &
  Recovery), producing ~5,800 chunks after ingestion.
- **Fully offline:** embeddings (`qwen3-embedding-0.6b`) and chat
  generation (`phi-3.5-mini`) both run locally via Microsoft Foundry
  Local — no data leaves the machine after the one-time model download.
- **Source attribution:** every answer names the module file it drew
  from, so a student can go back to that section of the textbook.
- **Responsible fallback:** if a question isn't covered in the modules,
  the assistant says so explicitly instead of guessing (verified in
  testing — see Section 7).
- **Two interfaces:** a command-line tool (`main.py`) and an optional
  Streamlit web UI (`app_streamlit.py`).

## 3. Live Demo Checklist

- [x] One question with a clear, correct, grounded answer — e.g. *"What
      is the difference between a router and a switch?"*, which correctly
      cited both `module_01_introduction_to_networking.txt` and
      `module_07_network_architecture.txt`.
- [x] One question outside the textbook's scope — e.g. *"What is the
      capital of France?"*, which correctly responded *"I don't have that
      information in my course materials"* instead of guessing.
- [ ] (Optional, for the live demo) run the same two questions through
      the Streamlit UI to show the alternate interface.

## 4. Design Decisions & Limitations

- **Chunking strategy:** paragraph-based splitting, capped at 800
  characters per chunk. This worked well for narrative sections but is
  not table-aware — a couple of answers (see Section 7, Q1) show the
  model misreading a table of subnet mask values that got flattened into
  plain text during chunking. Table-heavy pages are a known weak point
  of plain-text PDF extraction.
- **Retrieval method:** brute-force cosine similarity over all chunks,
  vectorized with numpy. This stayed fast (retrieval itself is a small
  fraction of total response time) even at ~5,800 chunks; a real vector
  database would only become necessary at a much larger scale.
- **Model size trade-off:** `phi-3.5-mini` was chosen for speed over a
  larger model, per the original plan's guidance to prioritize quick
  feedback for students. Testing showed this trade-off costs some
  precision on detailed technical facts (see Section 7).
- **Known limitations:**
  - Numeric/technical details (e.g. exact binary-to-decimal subnet
    conversions, which header field a specific value belongs to) are
    occasionally reported incorrectly by the small model, even when the
    correct source text was retrieved.
  - Source citations are sometimes listed even when the retrieved
    context didn't actually contain a usable answer (seen once, on a
    correctly-rejected out-of-scope question).
  - Response time (avg. 9.4s) is well above the original plan's ~1-3s
    target; see Section 6 for why, and why this isn't a concern for this
    dataset's size.

## 5. Lessons Learned

- **Chunk size and table content interact badly.** The textbook's tables
  (e.g. subnet mask reference tables) don't survive plain paragraph
  chunking well — numbers get separated from their row/column context,
  and the model then has to guess how to recombine them. A future
  improvement would be to detect and chunk tables separately, preserving
  row structure.
- **A small local model is fast but not fully reliable on precise
  technical facts.** For conceptual questions (what is a VLAN, what's
  the difference between a router and a switch) `phi-3.5-mini` performed
  well. For numeric/structural details (exact field placement in a
  header, binary-to-decimal conversions) it occasionally produced
  plausible-sounding but incorrect specifics. This matches the plan's
  own trade-off discussion (Week 4: "smaller models respond faster, but
  larger ones provide better answers").
- **The "I don't have that information" fallback works reliably.** All
  three deliberately out-of-scope questions in testing (capital of
  France, Istanbul weather, pizza recipe) were correctly rejected rather
  than answered with fabricated information — the most important
  responsible-AI behavior for this kind of assistant, and it held up
  under testing.
- **Foundry Local's SDK changed API shape between its early/experimental
  release and its GA release** (module name, method signatures for chat
  completion). Building against the currently-documented API and
  testing end-to-end early caught this before it became a bigger
  problem.

## 6. How to Run This Project

```bash
pip install -r requirements.txt
python main.py ingest
python main.py ask "What is a subnet mask?"
python test_queries.py   # regenerates TEST_RESULTS.md
```

See `README.md` for full setup and troubleshooting instructions.

## 7. Test Results Summary

Full detail in `TEST_RESULTS.md`. Headline numbers from the 13-question
test set (7 answerable, 3 unanswerable, 3 edge cases):

| Metric | Result |
|---|---|
| Fully correct | 9 / 13 |
| Partially correct (right idea, wrong detail) | 4 / 13 |
| Incorrect / hallucinated an answer it shouldn't have | 0 / 13 |
| Correctly declined out-of-scope questions | 3 / 3 |
| Average response time | 9.4s |
| Errors / crashes | 0 |

The four partially-correct answers were all conceptually sound but
contained a technical detail error (see Section 4 — table chunking and
small-model precision limits). None of the errors involved the
assistant confidently stating something false about material it hadn't
actually retrieved — the errors were in *interpreting* retrieved text,
not in fabricating unretrieved content.

**On response time:** the original plan targets ~1-3 seconds, based on a
much smaller dataset (5-10 short documents). This project intentionally
scaled up to a full 831-page textbook (~5,800 chunks), so the ~9.4s
average — mostly LLM generation time, not retrieval — is expected and
was treated as an acceptable trade-off for using the full, real course
material rather than a trimmed-down sample.