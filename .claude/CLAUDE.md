# TREC O&M workspace — rules for Claude

Owner: TREC Plumbing (Victoria, AU) virtual assistant. Directors: Aaron (111LS project), Robert (Flemington, 26B).

## Hard rules
- NEVER edit, move or delete any existing file in C:\repos\trec (all source .docx/.xlsx/.pdf/.zip are read-only).
- Create new files ONLY inside C:\repos\trec. Working files go in `.claude/` (notes, scripts, work).
- Deliverables for 111LS go in `C:\repos\trec\O&M 111LS\O&M\` as NEW .md files.
- No guessing of project facts. Every 111LS fact must trace to a file in
  `Trec Plumbing-111LS-2026-12-04-11-26-36-870\` (or the 111LS O&M folder). Unknowns -> question for Aaron.
- Tables must stay A4-printable (≤4–5 columns, short cell text).

## Layout
- `.claude/scripts/` — read-only extractors (docx/xlsx -> md).
- `.claude/work/extract/` — text dumps of source docs (regenerable).
- `.claude/notes/` — "second brain": research + per-source fact sheets.
  - `project_brief.md` — task brief and conventions (start here).
  - `au_hydraulic_om_research.md` — AU standards / frequencies research.
  - `reference_om_patterns.md` — how 26B (approved) and Flem OMs are built.
  - `111LS_*.md` — fact sheets mined from 111LS sources (with file/page refs).
  - `status.md` — current state of the 111LS deliverables and HOW TO UPDATE them when Aaron's answers arrive
    (edit `.claude/work/om_template.md` + `build_maint_schedule.py`, then re-run the scripts). Read this first.
