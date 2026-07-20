# Python Module 04 — File Handling & I/O Streams

"Cyber Archives" themed exercises on reading, writing, and safely managing files and standard streams.

## Exercises

| Ex | File | Goal |
|----|------|------|
| 0 | `ft_ancient_text.py` | Open, read, and always close a file (`try`/`finally`) |
| 1 | `ft_archive_creation.py` | Read → transform → write to a new file |
| 2 | `ft_stream_management.py` | Use `sys.stdin`, `sys.stdout`, `sys.stderr` explicitly |
| 3 | `ft_vault_security.py` | Safe file access with `with` context manager, returning `(success, result)` tuples |

## Concepts covered

- `open()` modes (`r`, `w`), `read()`, `write()`, `close()`
- Guaranteed cleanup: `try`/`finally` vs the `with` statement
- Standard streams: `stdin`, `stdout`, `stderr`
- Error handling for missing or inaccessible files
- Type hints for I/O (`IO[str]`, `str | None`, tuple returns)
