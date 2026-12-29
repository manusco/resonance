# Memory Recall: retrieve by meaning, do not load the whole brain

> As `.resonance/` and its memory grow, reading whole files is wasteful and blunt. The `02_memory.md` index (lessons plus settled decisions) loads at session start; recall pulls the deeper slices on demand.

## The tool

- **Recall relevant memory:** `py .forge/recall.py "<what you need to know>"` returns the top matching chunks from `.resonance/*.md` (including the loaded `02_memory.md` index and `memory/` leaf files), ranked by relevance. Use it before a task instead of opening every file. Default retrieval is pure-Python BM25 (offline, no dependency); set `RESONANCE_EMBED_CMD` to an embedding command to rank by meaning instead.

## Use the current decision

Read the decision for the relevant project, client and product. When a ledger exists, cite the active record by ID and supersede it through the ledger. An old note or closed experiment cannot override a current decision. Without a ledger, use the Decisions section of the project memory index.

## The rules

- `.resonance/*.md` stays the source of truth. Recall is an index over it, not a replacement.
- Recall is a starting point, not the last word. If the retrieved slices are thin, read the specific file. If they conflict, surface the conflict rather than guessing.
