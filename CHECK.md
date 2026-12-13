# CHECK — tes lokal gaya grader (13 Des 2026)

Metode: entry disalin ke folder temp, semua file di-chmod 0444 dan folder 0555 (read-only), lalu `main.py` dijalankan sebagai user `nobody` dari cwd `/` sebanyak dua kali dengan `MAKEFUN_OUTPUT_DIR` menunjuk folder output temp yang writable. Folder temp dibersihkan setelah tes.

Hasil:

- Run 1: exit 0.
- Run 2 (output yang sama): exit 0.
- `entry.txt` byte-identical antara run 1 dan run 2 (`cmp` bersih).
- Mode file hasil: 644, ukuran 139 byte (138 karakter + newline) — di dalam gate 1–160 karakter.
- Isi persis:

```
Bitcoin closes Friday, Dec 18 at $48,640: Dec 10's rejection at $50,434 left trapped longs overhead, so every rally toward $50k gets sold.
```

- `.makefun/freshness.json`: 287 byte (`wc -c`), round drand 34774853.
