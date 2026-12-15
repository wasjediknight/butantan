# butantan

# LonoImmune - A transcriptomic analysis pipeline for immune challenges in *Lonomia obliqua*

Reference-free, k-mer based pipeline (Python, Google Colab) that compares Illumina RNA-seq libraries from challenged *Lonomia obliqua* larvae with an unchallenged control. Registered at INPI (Brazil), process BR 51 2026 000477-2.

## Files

| File | What it is |
|---|---|
| `LonomiaImune_v1.ipynb` | **v1.0.0**, the version registered at INPI (hash in `resumo_hash.txt`). Called "v3.5" in the internal notebooks and in the article. Kept unchanged. |
| `LonomiaImune_v1.1.ipynb` | **v1.1.0**: v1.0.0 plus a guard against counting the same read twice (see below). Same k-mer selection and read-classification rules. |
| `recontagem_R1/` | Final count used in the article: every R1 read of each library counted once with the fixed k-mer set of v1.0.0, plus results and the Figure 2 script. |
| `Manual.txt` | Description of the pipeline blocks (v1.0.0). |
| `AlphaFold2.ipynb` | AlphaFold2 notebook. |
| `data/` | Data of the paper "Identification of a putative lonomia". |

## Pipeline

- Control k-mer baseline (persistent JSON + CSV) and immune k-mer signature (persistent TXT.GZ + seal `.meta.json`).
- Deterministic subsampling by read header.
- Per-read criterion with early exit: a read is treatment-associated if it has at least 3 k-mers from the set and they are at least 3% of its k-mers.
- Robustness: corrupted `.gz` files are skipped and logged.
- Reports: stacked bars (auto-log), % immune, enrichment factor, immune counts and percentages.

## v1.1.0: one read, one count

v1.0.0 read every FASTQ file in a library folder. When a folder held both the lane files (`_L001_R1`, `_L002_R1`, ...) and the concatenated files the sequencing facility derived from them (`_r1_..._-common/-unique`), the same reads were counted twice, and both mates of each fragment were counted as separate reads.

v1.1.0 adds, right after the file listing:

1. **One complete set per folder.** For each mate it uses either all lane files (`EXPECTED_LANES`, default L001 + L002) or the concatenated files (`-common` + `-unique`), never both. Lanes are preferred when complete; the files left out are listed in the log.
2. **R1 only by default** (`READ_MATES = "R1"`): one read per sequenced fragment. Use `"both"` to also count R2.
3. **Safety net.** The first `HEADER_CHECK_N` read headers of each selected file are compared; if the same read appears in two files the run stops (`STRICT_INPUT = True`).

Applied to the article's folders, the guard selects exactly the files used in `recontagem_R1/`, and the library totals match the sequencing facility's fastq-mcf reports.

## Counting for the article (`recontagem_R1/`)

| Library | R1 reads | Treatment-associated | % | Fold vs. control |
|---|---:|---:|---:|---:|
| Control | 19,134,075 | 8,222 | 0.043 | 1 |
| Bacteria 48 h | 17,353,403 | 2,304,994 | 13.28 | 309 |
| Bacteria 72 h | 34,314,981 | 1,114,717 | 3.25 | 75.6 |
| Yeast 24 h | 40,113,823 | 451,078 | 1.12 | 26.2 |
| Yeast 48 h (low depth) | 3,729 | 31 | 0.83 | 19.3 |
| Virus 24 h | 27,324,759 | 845,603 | 3.09 | 72.0 |
| Virus 48 h | 22,482,802 | 781,991 | 3.48 | 80.9 |
| Virus 72 h | 21,219,027 | 609,779 | 2.87 | 66.9 |

`resultados/resumo_execucoes_originais.csv` keeps the values of the original v1.0.0 runs, before duplicated reads were removed.
