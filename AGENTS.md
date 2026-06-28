# AGENTS.md

This file gives coding agents instructions for building DocWeaver.

## Mission

Build DocWeaver as a modular, deterministic document build pipeline.

## Non-negotiable rules

- Never modify source documents.
- Write output only to the configured output folder.
- Keep source and output paths separate in MVP.
- Use Python 3.12+.
- Use type hints.
- Use pathlib.
- Use pydantic for config and models.
- Use typer for CLI.
- Use pytest.
- Add tests for every feature.
- Keep modules small and focused.
- Update documentation when behavior changes.

## Recommended build order

1. Create package structure.
2. Implement config loading.
3. Implement scanner.
4. Implement source hashing.
5. Implement cache.
6. Implement TXT and Markdown converters.
7. Implement DOCX converter.
8. Implement PDF converter.
9. Implement metadata processor.
10. Implement knowledge index.
11. Implement link engine.
12. Implement backlink engine.
13. Implement CLI commands.
14. Add tests.
15. Update docs.

## Definition of done

A task is done when:

- Code works.
- Tests pass.
- Documentation is updated.
- Errors are handled clearly.
- The implementation does not mutate source files.
