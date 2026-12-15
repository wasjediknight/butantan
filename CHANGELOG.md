# Changelog

## v1.1.0 (2026-12-14)

- Guard against counting the same read twice: one complete file set per folder (lanes or concatenated files, never both), R1 only by default (`READ_MATES`), and the run stops if the same read header appears in two files (`STRICT_INPUT`).
- Files left out are listed in the log; `arquivos_detectados.txt` now records only the files used.
- k-mer selection and read-classification rules unchanged.
- `recontagem_R1/`: R1-only recount of the article's eight libraries with the fixed v1.0.0 k-mer set (SHA-256 prefix `f9312d3c`), results and Figure 2 script.

## v1.0.0 (2026-01-23)

- Version registered at INPI (BR 51 2026 000477-2). Internal name: v3.5.
