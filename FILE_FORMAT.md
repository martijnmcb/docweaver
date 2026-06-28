# File Format Specification

## Markdown output

Each generated Markdown file consists of:

1. YAML frontmatter
2. Converted content
3. Optional managed sections

## Frontmatter

Example:

```yaml
---
id: "doc_123"
title: "Planning"
source_path: "SmartWheels/Planning.docx"
source_type: "docx"
source_hash: "..."
created_at: "2026-06-28T10:00:00Z"
modified_at: "2026-06-28T10:00:00Z"
tags:
  - smartwheels
aliases:
  - routeplanning
  - ritplanning
docweaver:
  version: "0.1.0"
---
```

## Managed sections

Managed sections use HTML comments.

```markdown
<!-- docweaver:backlinks:start -->
## Verwijzingen vanuit andere documenten

- [Facturatie](../Facturatie.md)

<!-- docweaver:backlinks:end -->
```

DocWeaver may overwrite content between start and end markers.

## documents.json

Generated at:

```text
_index/documents.json
```

Example:

```json
{
  "version": "1.0",
  "documents": [
    {
      "id": "doc_123",
      "title": "Planning",
      "source_path": "SmartWheels/Planning.docx",
      "output_path": "SmartWheels/Planning.md",
      "aliases": ["routeplanning"],
      "tags": ["smartwheels"],
      "outgoing_links": ["doc_456"],
      "incoming_links": ["doc_789"]
    }
  ]
}
```

## backlinks.json

```json
{
  "version": "1.0",
  "backlinks": {
    "doc_123": ["doc_456", "doc_789"]
  }
}
```

## graph.json

```json
{
  "version": "1.0",
  "nodes": [
    {"id": "doc_123", "title": "Planning"}
  ],
  "edges": [
    {"source": "doc_456", "target": "doc_123", "type": "link"}
  ]
}
```

## Cache format

Cache is an implementation detail but should be human-readable in early versions.

```json
{
  "version": "1.0",
  "entries": {
    "SmartWheels/Planning.docx": {
      "sha256": "...",
      "output_path": "SmartWheels/Planning.md",
      "last_built_at": "2026-06-28T10:00:00Z"
    }
  }
}
```
