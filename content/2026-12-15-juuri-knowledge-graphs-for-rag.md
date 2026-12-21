Title: Two Projects, One Small Library: Knowledge Graphs for RAG with Juuri
Date: 2026-12-15
Category: Generative AI
Tags: python, knowledge-graph, rag, hr-tech, open-source, juuri
Summary: How I used the open-source Juuri library to add time-aware and relationship-aware knowledge graphs to RAG in two projects, a cricket Q&A app and an HR analytics chatbot, with measured results and the parts I had to build myself.

## Where plain RAG goes wrong

Most "chat with your data" systems split documents into chunks, embed them and hand the closest chunks to a language model. That works well for handbooks and policies. It struggles with two other kinds of question:

- **Time:** "Which series did Australia host in 2024?" The closest chunks may describe a 2023 tour or a tournament in another country. Similar is not the same as correct.
- **Relationships:** "Who reports to Priya, and who in that team knows Python?" The answer is not in any one paragraph. It sits in the links between people, teams and skills.

I used Juuri on both problems, in two separate projects. This post covers how each one worked, what I measured and what I had to build myself.

## What Juuri is

Juuri (pronounced "JooRi", Finnish for "root") is an open-source Python library (MIT licence) built for knowledge graphs in RAG. It stores facts as triples of subject, predicate and object:

```text
Asha (EMP-0101)    REPORTS_TO    Ravi (EMP-0042)
```

Each fact can carry its source, chunk, confidence and the dates when it was true. You can query facts directly, or let Juuri find the entities closest to a question and follow links outward from them. The store lives in memory and saves to a single JSON file, with no database server.

Both projects were built on version 0.4.0. Version 0.5.0 came out on 11 December 2026 and the API may change, so pin the version:

```bash
pip install juuri==0.4.0
```

## Project 1: CricPal, what was true, and when

CricPal answers questions over two CSV files: 25 cricket series with dates and match counts, and about 102,000 ODI batting rows aggregated into 2,816 career records.

### Dated facts

```python
import juuri as jr

store = jr.TripleStore()

store.add(
    "West Indies tour of Australia, 2024", "HOSTED_BY", "Australia",
    source="series.csv",
    chunk_id="West Indies tour of Australia, 2024#0",
    valid_from="2024-01-16", valid_to="2024-02-13",
)

# only facts valid on that day
list(store.find(predicate="HOSTED_BY", obj="Australia",
                as_of="2024-01-20"))
```

### How the pieces fit

```text
Question
  -> year, format and team detection
  -> FAISS vector search
  -> date and team filter
  -> graph expansion with citations
  -> local LLM (Ollama)
```

Juuri provides the dated, sourced fact store, the "as of" queries, persistence and the cited context. My code handles CSV parsing, the FAISS index, question parsing and ranking. For questions such as "Top 5 batters by runs for India", no LLM is involved: Python sorts the totals and prints them, so the numbers cannot be invented.

### Measured results

I built a vector-only RAG alongside it with the same embeddings, index, data and prompt. I then ran 11 questions without an LLM, scoring only which records were retrieved. Correct answers came from plain Python filters on the CSV files.

| Question type (count) | Normal RAG (recall / precision) | Graph version (recall / precision) |
| --- | --- | --- |
| Lookup by name (2) | 100% / 20% | 100% / 25% |
| Year, team and format (4) | 50-100% / 20-60% | 100% / 67-100% |
| Rankings (4) | 0% / 0% | 100% / 100% |
| Lookup by player ID (1) | 0% / 0% | 100% / 100% |
| **Average** | **43% / 20%** | **100% / 83%** |

Read these with care. I wrote the questions, and most are filters or rankings, which favour this design. Much of the gain also comes from my own date filtering and ranking code, not from Juuri alone. Lookups by name were close to a tie.

## Project 2: HR analytics chatbot, who is connected to whom

In an HR analytics platform, people ask questions in plain language and get answers with sources. A vector database handles documents such as policies. A Juuri graph handles questions about people and their links.

### What went into the graph

Reporting lines, business units, locations, roles, skills, training, certifications, awards, project allocations and open requisitions. The data was already structured, so I added it with `store.add` and used no LLM extraction. Pay, benefits, gender, ratings, dates of birth and contact details were never read, so the graph cannot reveal them.

```python
store.add("Asha (EMP-0101)", "REPORTS_TO", "Ravi (EMP-0042)",
          source="hr-records")
store.add("Asha (EMP-0101)", "HAS_SKILL", "Python",
          source="hr-records")

store.embed(embedder)

hits = store.retrieve("Who in Engineering knows Python?", embedder,
                      seeds=3, hops=1)
```

The names and IDs here are examples. Retrieved facts are checked against what the signed-in person may see, then passed to the chat as one more numbered source.

### What I had to solve

1. **Permissions.** Juuri does not know who is asking. I recorded whom each fact was about, their unit and its sensitivity, and filtered after retrieval. For restricted readers, I matched more starting entities first so that enough facts survived.
2. **Async servers.** Juuri calls `embed()` synchronously, which would stall an async web server. I computed vectors first with an async client, cached them by name and gave Juuri an embedder that only looks them up:

    ```python
    class PrecomputedEmbedder:
        def __init__(self, vectors):
            self._vectors = vectors

        def embed(self, texts):
            return [self._vectors[t] for t in texts]
    ```

3. **Fresh data.** There is one in-memory graph per company. When HR data changes, the old graph keeps answering while the new one is built.
4. **Numbers.** Headcount and tenure are calculated from the records. The graph is only for relationships.

## What the two projects taught me

CricPal needed facts tied to dates. The HR chatbot needed links between people, skills and projects. Juuri is a building block, not a finished RAG product. In both projects it held the facts and their sources, and my code made the decisions around them. Both used structured data, so I have not tested its LLM text extraction.

## When to use it

Use Juuri when your data has clear entities and links, when facts change over time or when you must show where an answer came from. Stick with vector search for open-ended questions over long free text. For very large graphs, look at a dedicated graph database. Juuri keeps everything in memory, and I have not tested it at that scale.

## Contributing

Ideas from my own use:

- A permission filter hook in `retrieve`.
- An async-friendly embedder interface.
- A guide to rebuilding a graph while another keeps serving.

Bug reports, examples and documentation fixes help too. Open an issue before sending a large change.

## Resources

- Package page: [https://pypi.org/project/juuri/](https://pypi.org/project/juuri/)
- Source code: [https://github.com/kactlabs/juuri](https://github.com/kactlabs/juuri)
