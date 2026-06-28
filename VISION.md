# Vision

## Why DocWeaver exists

DocWeaver exists because important knowledge often lives in formats that are hard to connect, search, version and use with modern AI tools.

Word documents, PDFs and text files are useful for writing and distribution, but they are poor as a living knowledge system. They are often duplicated, buried in folders, inconsistently named and disconnected from each other.

DocWeaver turns those documents into a Markdown Knowledge Base.

The goal is not only conversion. The goal is to make knowledge navigable.

## The problem

Most document collections suffer from the same issues:

- Information is scattered across folders.
- Related documents do not link to each other.
- Duplicates and outdated versions are hard to detect.
- Searching depends on filenames or full-text search only.
- AI tools get documents as isolated context instead of connected knowledge.
- Documentation websites require manual maintenance.
- Original files must often remain untouched for operational or legal reasons.

## The DocWeaver approach

DocWeaver treats documents as source material and Markdown as build output.

This is similar to software compilation:

```mermaid
flowchart LR
    A[Source documents] --> B[Build pipeline]
    B --> C[Markdown Knowledge Base]
    C --> D[Obsidian]
    C --> E[MkDocs]
    C --> F[Git]
    C --> G[AI / RAG]
```

The source folder remains intact. The output folder can be regenerated at any time.

## Design philosophy

### Plain text wins

Markdown is readable, diffable, portable and supported by many tools.

### Relationships matter

A knowledge base is more than documents. Links, backlinks, aliases, tags and graphs make relationships explicit.

### Deterministic first, AI second

The daily build should be predictable. AI may suggest tags, aliases or summaries, but the core build must work without AI.

### No vendor lock-in

DocWeaver should work with open files and open formats wherever possible.

### Build, do not mutate

Source documents are input only. All enrichment happens in the output folder.

## Long-term vision

DocWeaver should become a general document build platform.

Future outputs may include:

- Obsidian vaults
- MkDocs sites
- Docusaurus sites
- JSON indexes
- Knowledge graphs
- Search indexes
- RAG-ready document stores
- Local AI assistant context

## Success looks like this

A user points DocWeaver at a folder with thousands of documents and receives a structured, searchable, linked Markdown knowledge base that can be browsed, versioned and used by AI.

The user should feel that their archive has become alive.
