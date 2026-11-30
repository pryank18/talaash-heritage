# Ledger update waiting to be applied (30 Nov 2026)

This desk run could not push content/universe.json (the git route was refused; the file connector can only rewrite the whole 88 KB file, which risks retyping errors). Apply with `git apply render/sitefile/02-bhitargaon/ledger.patch` from the repo root, run `python3 tools/check_universe.py` (passed locally on 30 Nov: 124 items, 22 series), commit and delete this note and the patch.

Changes to item tl-site-file-02-bhitargaon only (edited in place, no re-sort):
- status: "idea" → "building"
- page: null → "early-structural-temples"
- sources: → "Cunningham, ASI Reports XI (1880), pp. 40-46; Vogel, ASI Annual Report 1908-09, pp. 6, 8, 12; Zaheer, The Temple of Bhitargaon (Delhi: Agam Kala Prakashan, 1981). Pages per claim in render/sitefile/02-bhitargaon/brief.md"
- notes: prefixed with "desk done 2026-11-30; 18 claims kept, 8 dropped (render/sitefile/02-bhitargaon/checks.md). "
