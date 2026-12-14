# Ledger update waiting to be applied (14 Dec 2026)

This desk run could not push content/universe.json: the git proxy refused write access to this repository for the scheduled run, and rewriting the whole ledger through the file connector risks retyping errors. Apply with `git apply render/sitefile/04-kanheri-water/ledger.patch` from the repo root (checked 14 Dec: applies cleanly to main fa00930, alone or after the 02-bhitargaon and 03-inamgaon patches; all three together pass), run `python3 tools/check_universe.py` (passed locally: 137 items, 22 series), commit, and delete this note and the patch.

Changes to item tl-site-file-04-kanheri-water only (edited in place, no re-sort):
- status: "idea" → "building"
- page: null → "kanheri-caves-monastic-landscapes"
- sources: → Fergusson and Burgess 1880 pp. 348–360; Lüders, EI X appendix pp. 103–104; Burgess and Bühler, ASWI V p. 78 No. 11; Kielhorn, IA 13 p. 133
- notes: prefixed with "desk done 2026-12-14; 10 claims kept plus 1 Debated timeline label, 3 dropped …"

Still waiting: render/sitefile/02-bhitargaon/ledger.patch (30 Nov) and render/sitefile/03-inamgaon/ledger.patch (7 Dec). All three apply together.
