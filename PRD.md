# Product Requirements Document: DocWeaver

## Product name

DocWeaver

## Summary

DocWeaver is a cross-platform Python application that converts document collections into an interconnected Markdown Knowledge Base.

It reads documents from a source folder, converts them to Markdown, preserves the directory structure and enriches output with metadata, internal links, backlinks and indexes.

Original source files are never modified.

## Goals

DocWeaver must:

- Convert DOCX files to Markdown.
- Convert PDF files to Markdown.
- Convert TXT files to Markdown.
- Copy and enrich existing Markdown files.
- Preserve folder structure.
- Extract or copy media where possible.
- Add YAML frontmatter.
- Build a central document index.
- Generate internal Markdown links.
- Generate backlinks.
- Support incremental builds.
- Provide a command-line interface.
- Support configuration through `docweaver.yaml`.

## Non-goals for MVP

The MVP will not include:

- OCR for scanned PDFs.
- AI-generated summaries.
- Embeddings.
- Vector databases.
- Web UI.
- Multi-user permissions.
- Cloud synchronization.

The architecture must allow these later.

## Target users

- Developers maintaining technical documentation.
- Data analysts organizing project documents.
- Product teams building knowledge bases.
- Organizations with many Word and PDF documents.
- AI users preparing document collections for RAG.

## Primary user stories

### Convert a folder

As a user, I want to convert a folder of DOCX and PDF files into Markdown so that I can use the output in Git and Obsidian.

### Preserve my original files

As a user, I want my source files to remain untouched so that I can safely run DocWeaver on important folders.

### Generate links

As a user, I want documents to link to related documents so that I can navigate the knowledge base like a wiki.

### Generate backlinks

As a user, I want each document to show which other documents refer to it so that I can understand relationships.

### Run daily

As a user, I want the build to support incremental updates so that I can schedule it daily.

## Functional requirements

### Scanner

- Recursively scan source folder.
- Apply ignore patterns.
- Detect supported file types.
- Preserve relative paths.
- Generate stable document IDs.

### Converter

- Convert supported files to Markdown.
- Preserve headings, lists, tables and links where possible.
- Extract media where supported.
- Fail gracefully and log errors.

### Cleaner

- Normalize whitespace.
- Normalize headings.
- Remove conversion artifacts where possible.
- Keep content readable.

### Metadata

Each Markdown file must contain YAML frontmatter:

```yaml
---
id:
title:
source_path:
source_type:
source_hash:
created_at:
modified_at:
tags: []
aliases: []
---
```

### Knowledge index

Build `_index/documents.json` containing:

- document ID
- title
- output path
- source path
- source hash
- tags
- aliases
- outgoing links
- incoming links

### Link engine

- Detect references to document titles and aliases.
- Generate relative Markdown links.
- Avoid linking inside code blocks and frontmatter.
- Avoid linking a document to itself.
- Avoid duplicate links in the same sentence where possible.

### Backlink engine

- Add or update a managed backlinks section.
- Backlinks must be generated from the link graph.
- The section must be clearly marked as managed by DocWeaver.

### CLI

Commands:

```bash
docweaver init
docweaver build
docweaver rebuild
docweaver watch
docweaver validate
docweaver stats
docweaver clean
```

## Non-functional requirements

- Python 3.12+
- Windows, macOS and Linux support
- Deterministic output
- Safe path handling
- Clear logging
- Testable modules
- No network dependency in core build
- Reasonable performance on thousands of documents

## Acceptance criteria

MVP is complete when:

- A configured source folder can be built into a separate output folder.
- DOCX, PDF, TXT and Markdown are handled.
- Frontmatter is added.
- `_index/documents.json` is generated.
- Internal links are generated.
- Backlinks are generated.
- Incremental build skips unchanged files.
- CLI commands work.
- Tests exist for core modules.
