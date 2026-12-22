# MORPHOS-Micro — master research handoff
**2026-12-21 | animal epithelial single-cell repair | research software, not biological validation**

## Start here
The objective is deliberately smaller than skin regeneration: determine the minimum mechanisms necessary to close a single-cell-sized gap in an animal epithelial monolayer, using published evidence and computational tests only. First predict coverage and cell footprints, then examine organization and closure stability. Do not equate gap closure with replacing a lost cell, restoring tissue material, barrier function, or regeneration of skin. No biological mechanism is proven by the new benchmarks. No independent scientific approval. M1 and M2 are false for the original project. The original eight required animal gates and contract are unchanged.

This archive contains all 88 MORPHOS ZIP checkpoints visible in the working conversation and Library at packaging time, with lossless byte-level reconstruction of every original archive, plus a searchable catalog, new Micro experiments and swarm scaffolding. There may be older or missing artifacts not available to this session (see limitations). The historical ZIP bytes are represented by deduplicated payloads and exact reconstruction recipes; recovered archives are immutable. Never extract them all into one directory: names overlap. Do not execute archived code without inspecting provenance, dependencies, and permissions. Some historical archives contain paused research, third-party data/code or historical API discussions; preserve them locally but do not activate, upload to an agent, or redistribute these materials without scope and license review. The Micro API scaffold sends only this branch's small explicit text inputs; it does not upload legacy archives or operate on them automatically.

## Quickstart (Python 3.10+; no dependencies for benchmarks)
```
python micro/run.py
python micro/geometry.py
python swarm/run_swarm.py --dry-run
python verify.py
python legacy/restore.py --list
# Restore an exact historical archive only when needed:
python legacy/restore.py --archive MORPHOS_Conservative_Merge_2026-12-18.zip
# Or recover all 88 (about 527 MB of original ZIPs):
python legacy/restore.py --all
```
Read `RESEARCH_PLAN.md`, `micro/protocol.json`, `micro/geometry_protocol.json`, `reference/evidence.md`, `swarm/ROLES.md`, and `legacy/INDEX.md`. The JSON outputs of both new experiments were produced and replayed exactly in the current run. The API scaffold is optional, not deployed, and has not made paid calls. `swarm/ROLES.md` explains costs and how to launch a bounded round. A ZIP is used instead of one giant text file to preserve binary simulation arrays, original code and checkpoints. Extract this outer ZIP locally first; restore selected historical archives with the supplied script, then use the catalog to retrieve only relevant text/data to each agent. Agents should not consume the entire archive as a prompt.

## Current decision
MICRO-0001: a 5x5 grid with 24 discrete cells and one hole has 25 reachable vacancy positions and 80 directed single-swap transitions; all retain one vacancy. The conservative scalar proxy converges toward 24/25 = 0.96 per site, not full coverage; it only redistributes missing material in that toy scalar representation. MICRO-0002: exact nearest-edge triangular partition of the one square gap shows geometric coverage is feasible with 24 cells if four neighbors each extend their footprint by 25%; average footprint expansion across 24 cells is 4.1667%. This is a geometric witness, not a simulated cell response. Next: one prospectively defined geometric dynamics model and a source-matched animal wound-area benchmark; do not add molecular signaling merely to produce closure.

## Preservation and provenance
`animal_resolution_plan_2026_12_10/animal_validation_contract_v2.json` is copied verbatim from the conservative merge archive, verified SHA256 1161a62a4641d8e7c4b2125cef00e367e9d27919127e36072fa4e8b739edbaac. `legacy/blobs/` and `legacy/recipes.json` encode the intact original ZIP byte streams. `legacy/restore.py` reconstructs originals byte-for-byte into `legacy/restored/` by default and verifies their original SHA256. `legacy/catalog.json` contains file names, archive SHA256, sizes, ZIP integrity check and members. `legacy/INDEX.md` is a short map; `legacy/continuations.md` collects available checkpoint continuation records for targeted retrieval. `MANIFEST.json` hashes all packaged files except itself. `verify.py` verifies package payloads and recomputes all 88 original archive hashes directly from the recipes without extracting the historical archives. Historical individual payload hashes and numerical claims are not all rerun in this packaging operation: CRC verifies readability, not scientific correctness. Original contract status fields stay as archived. Separate Micro-specific engineering and animal evidence gates are described in the plan.
