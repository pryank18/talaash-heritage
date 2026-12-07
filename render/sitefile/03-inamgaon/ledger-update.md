# Ledger update waiting to be applied (7 Dec 2026)

This desk run could not push content/universe.json: the cloud shell's git token is invalid, and the file connector can only rewrite the whole ledger, which risks retyping errors. Apply with `git apply render/sitefile/03-inamgaon/ledger.patch` from the repo root (checked 7 Dec: applies cleanly to main 9840df2, alone or after the 02-bhitargaon patch), run `python3 tools/check_universe.py` (passed locally: 130 items, 22 series), commit, and delete this note and the patch.

Changes to item tl-site-file-03-inamgaon only (edited in place, no re-sort):
- status: "idea" → "building"
- page: null → "heritage-sites-in-maharashtra"
- sources: → the 1971 first-season report (Asian Perspectives 14, pp. 139–146); the 1988 final report not readable this run
- notes: prefixed with "desk done 2026-12-07; 19 claims kept (17 on screen), 7 dropped or reworded (render/sitefile/03-inamgaon/checks.md); first season only. "

Still waiting from 30 Nov: render/sitefile/02-bhitargaon/ledger.patch (Bhitargaon → building). Both apply together.
