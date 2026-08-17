# Local RAG Q&A Assistant — CompTIA Network+ Study Edition (Foundry Local)

This project is a working implementation of the Week 3-4 scope (data
ingestion → embedding → SQLite → retrieval → LLM integration → UI) from
the `Summer School Foundry Local Plan` document, now loaded with real
course content: the **MIS-252 Network+ (CompTIA N10-008) textbook**,
split into its 12 modules. Everything runs **fully offline**, powered by
Microsoft **Foundry Local**.

## What's in `sample_docs/`

The original 831-page course PDF was split into one file per textbook
module:

| File | Module |
|---|---|
| `module_01_introduction_to_networking.txt` | Introduction to Networking |
| `module_02_infrastructure_and_documentation.txt` | Infrastructure & Documentation |
| `module_03_addressing.txt` | Addressing |
| `module_04_protocols.txt` | Protocols |
| `module_05_cabling.txt` | Cabling |
| `module_06_wireless_networking.txt` | Wireless Networking |
| `module_07_network_architecture.txt` | Network Architecture |
| `module_08_segmentation.txt` | Segmentation |
| `module_09_wide_area_networking.txt` | Wide Area Networking |
| `module_10_risk_management.txt` | Risk Management |
| `module_11_security_in_network_design.txt` | Security in Network Design |
| `module_12_performance_and_recovery.txt` | Performance & Recovery |

Page headers/footers and copyright boilerplate were stripped during
extraction; each file keeps the module's narrative text in reading order.

## Architecture

```
sample_docs/*.txt  --ingest.py-->  SQLite (knowledge.db)
                                        |
user question --retrieve.py--> top-K most relevant chunks (numpy, vectorized)
                                        |
                              answer.py --> Foundry Local LLM --> answer
```

- `db.py` — SQLite schema and CRUD helpers
- `foundry_client.py` — single central client for Foundry Local
  (embedding model: `qwen3-embedding-0.6b`, chat model: `phi-3.5-mini`)
- `ingest.py` — splits documents into chunks, embeds them in sub-batches
  (32 at a time — this dataset produces ~5,800 chunks total), writes to
  the database
- `retrieve.py` — embeds the query, finds the top-K chunks via a
  vectorized cosine similarity (fast even with thousands of chunks)
- `answer.py` — adds the retrieved context to a Network+-specific system
  prompt and asks the LLM
- `main.py` — CLI (`ingest`, `ask`, `chat` commands)
- `app_streamlit.py` — optional simple web UI

## Setup (on your own machine — Windows or macOS)

This code is meant to run on a machine that has the Foundry Local runtime
installed.

1. Install Foundry Local (official instructions):
   https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local

2. Install the project dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   > **Note:** Since Foundry Local's GA release, the package is
   > `foundry-local-sdk` (Python module name `foundry_local_sdk`). This is
   > enough for macOS/Linux and for Windows users who don't need hardware
   > acceleration. On Windows, if you want GPU/NPU acceleration, install
   > `foundry-local-sdk-winml` instead — don't install both at once (edit
   > the relevant line in requirements.txt).

3. (Optional) For the Streamlit UI:
   ```bash
   pip install streamlit
   ```

### Troubleshooting

- **`ModuleNotFoundError: No module named 'foundry_local'`** → an old/wrong
  package name was used. Run `pip install foundry-local-sdk` and try again.
- On first run, the models (`qwen3-embedding-0.6b`, `phi-3.5-mini`) are
  downloaded automatically — this is the only step that needs internet
  access. After that, everything runs offline.
- **Ingestion takes a while** — this dataset produces roughly **5,800
  chunks** across 12 modules. `ingest.py` embeds them in batches of 32
  and prints progress (`embedding 320/424 chunks...`) so you can see it's
  working. Expect this first run to take several minutes depending on
  your hardware.

## Usage

### 1) Load the course modules (ingestion)

```bash
python ingest.py
# or
python main.py ingest
```

This splits each module file into paragraph-level chunks, computes an
embedding for each chunk, and writes them to `knowledge.db` (SQLite).
Re-running it clears and rebuilds the database from scratch (use `python
main.py ingest --append` to add without clearing).

### 2) Ask a question (CLI)

One-off question:
```bash
python main.py ask "What is a subnet mask?"
python main.py ask "What's the difference between TCP and UDP?"
python main.py ask "What are the 802.11 WLAN standards?"
```

Interactive chat loop:
```bash
python main.py chat
```

### 3) (Optional) Web UI

```bash
streamlit run app_streamlit.py
```

## Responsible-Output Rules

The system prompt is designed to follow these rules:

- The model uses **only** the context found through retrieval from the
  course modules.
- If the answer isn't in the context, the model says "I don't have that
  information in my course materials" instead of making something up.
- The answer ends with the source module file name that was used.

## Ideas for Extension (Phase 3 — Testing & Documentation)

- Prepare a list of exam-objective questions (see Module content on
  CompTIA N10-008 objectives) and check whether the assistant answers
  them correctly, citing the right module.
- Include a few questions you know are **not** covered (or only partially
  covered) to confirm the bot says it doesn't know rather than guessing.
- If retrieval quality feels off for some topics, try increasing `top_k`
  in `answer.py` (currently 4) or adjusting `MAX_CHUNK_CHARS` in
  `ingest.py` (currently 800) and re-ingesting.
- Measure response times; with ~5,800 chunks, retrieval itself should
  stay fast (vectorized cosine similarity), so most of the latency comes
  from the LLM generation step.

## Resources

- Foundry Local overview: https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local
- Official RAG application tutorial: https://learn.microsoft.com/en-us/azure/foundry-local/tutorials/tutorial-build-rag-app
- Community blog example: https://techcommunity.microsoft.com/blog/azuredevcommunityblog/building-your-first-local-rag-application-with-foundry-local/4501968

## Note on Course Content

`sample_docs/` contains extracted text from the MIS-252 Network+ textbook
(© Cengage Learning), used here for personal/educational purposes as part
of a course assignment. Do not redistribute this content publicly.