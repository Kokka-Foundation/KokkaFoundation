# Legal

Kokka Foundation's governance documents. Each document is kept in three forms:

| Folder | What's in it |
|---|---|
| [`source/`](source/) | The Markdown text of every document, plus `bylaws.data.json`. Edit these. |
| [`word/`](word/) | Branded Word documents, generated from `source/`. |
| [`pdf/`](pdf/) | PDFs of the Word documents, for sending and signing. |

`word/` and `pdf/` each contain the same three folders:

| Folder | Documents | Status |
|---|---|---|
| `Governing Documents/` | Bylaws, Conflict of Interest Policy, Partnership Framework | Conflict of Interest Policy adopted November 27, 2026. Bylaws and Partnership Framework: drafts for review by Pennsylvania nonprofit counsel; adopted by Board vote |
| `Board Service Agreements/` | A blank agreement, plus copies for each director | Ready to sign |
| `Independence Questionnaires/` | The blank questionnaire only | Completed every year. Per-director and completed copies are confidential and kept in `legal/private/`, which git ignores |

After editing a file in `source/`, run `tools/build_legal.sh` to regenerate `word/` and
`pdf/`. The Bylaws Word document is edited directly; the script only converts it to PDF.

Signed Board Service Agreements and the adopted Conflict of Interest Policy are in
`Signed 2026-11-27/`. Completed Independence Questionnaires are confidential: the form promises
directors their answers are shared only with the Board and its advisers. Keep them in
`legal/private/`, never in git.
