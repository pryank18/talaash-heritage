# Ledger update waiting to be applied (21 Dec 2026)

This desk run could not push content/universe.json: git write access to this repository was refused for the scheduled run, and the file (115 KB) is too large to rewrite safely through the file connector. From the repo root run `git apply render/sitefile/05-kalibangan-field/ledger.patch`, then `python3 tools/check_universe.py`, commit, and delete this note and the patch.

Tested on main 7c04c8a: applies cleanly alone and after the 02, 03 and 04 patches, which are also still waiting; the checker passes with all four applied (143 items, 22 series).

Changes to item tl-site-file-05-kalibangan-field only, edited in place:
- status: "idea" → "building"
- page: null → "heritage-sites-in-rajasthan"
- sources: the works read
- notes: prefixed with "desk done 2026-12-21; 15 claims kept, 4 dropped"
