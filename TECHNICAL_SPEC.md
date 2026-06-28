# Technical Specification

## Runtime

- Python 3.12+
- Cross-platform
- CLI-first
- Configuration via YAML
- Optional plugin loading

## Core models

### SourceDocument

Represents a file discovered in the source tree.

Fields:

- id
- source_path
- relative_path
- file_type
- size_bytes
- modified_at
- sha256

### MarkdownDocument

Represents converted or loaded Markdown.

Fields:

- id
- title
- markdown
- frontmatter
- source_document
- output_path
- media
- outgoing_links
- incoming_links

### BuildContext

Shared during a build.

Fields:

- config
- logger
- cache
- documents
- index
- plugin_registry

## Hashing

Use SHA256 of file bytes.

The hash is used to detect whether conversion is needed.

Cache entry:

```json
{
  "source_path": "SmartWheels/Planning.docx",
  "sha256": "...",
  "output_path": "SmartWheels/Planning.md",
  "last_built_at": "2026-06-28T12:00:00Z"
}
```

## Document IDs

Document IDs must be stable.

Recommended algorithm:

1. Normalize relative source path.
2. Lowercase.
3. Replace path separators with `/`.
4. Generate SHA1 or UUID5 from normalized path.

## Title detection

Priority:

1. Existing frontmatter `title`.
2. First H1 heading.
3. Source filename without extension.

## Conversion strategy

### DOCX

Preferred:

- Pandoc if available.
- Fallback: markitdown.

### PDF

Preferred:

- markitdown for text PDFs.
- Fallback later: OCR pipeline.

### TXT

Read as UTF-8 with fallback detection.

### Markdown

Read, normalize and enrich.

## Link generation

Inputs:

- document titles
- aliases
- configured glossary
- existing links

Rules:

- Do not link inside code fences.
- Do not link inside inline code.
- Do not link inside frontmatter.
- Do not link existing Markdown links.
- Do not link images.
- Do not link self.
- Prefer longest alias match first.
- Limit repeated links per target per document if configured.

## Relative links

Output links must be relative from the current Markdown file to the target Markdown file.

Example:

```markdown
[Planning](../SmartWheels/Planning.md)
```

## Backlinks

Backlinks are derived from generated and existing links.

Backlinks section:

```markdown
<!-- docweaver:backlinks:start -->
## Verwijzingen vanuit andere documenten

- [Facturatie](../Facturatie.md)
- [Beschikkingen](../Beschikkingen.md)

<!-- docweaver:backlinks:end -->
```

## Incremental build

A build consists of two phases:

1. Conversion phase: only changed source documents are reconverted.
2. Graph phase: links and backlinks may be recalculated globally.

This means a document may not be reconverted but may still be rewritten if its backlinks change.

## Logging

Use structured logging.

Log levels:

- DEBUG
- INFO
- WARNING
- ERROR

Required build summary:

- total scanned
- converted
- skipped
- failed
- links created
- backlinks created
- duration

## Error handling

A single failed document must not fail the entire build by default.

Strict mode may fail the build on first error.

## Performance

Initial target:

- 1,000 small documents in under a few minutes on a typical desktop.
- Incremental run should be significantly faster.

## Tests

Use pytest.

Required test categories:

- config validation
- scanner behavior
- path handling
- hash calculation
- title extraction
- link insertion
- backlink generation
- CLI smoke tests
