#!/bin/bash
# Build every legal document as branded .docx (legal/word/) + .pdf (legal/pdf/)
# from the Markdown sources in legal/source/.
# The Bylaws .docx is maintained directly and is only converted to PDF here.
set -e
R="python3 $(dirname "$0")/render_legal.py"
cd "$(dirname "$0")/.."
T=brand/templates/foundation-governance.docx
SRC=legal/source
G="legal/word/Governing Documents"
A="legal/word/Board Service Agreements"
Q="legal/word/Independence Questionnaires"
FS="Shawn Krishnan, Founding Director"
mkdir -p "$G" "$A" "$Q"

$R $T $SRC/conflict_of_interest_policy.md "$G/Conflict of Interest Policy - Kokka Foundation.docx" "Governing document"
$R $T $SRC/partnership_framework.md "$G/Partnership Framework - Kokka Foundation.docx" "Governing document"

$R $T $SRC/board_service_agreement.md "$A/Board Service Agreement - Blank.docx" "Board Service Agreement" compact "Foundation signer=$FS"
for n in "Avhan Misra" "Ishaan Ravichander" "Joseph Kalarickal"; do
  $R $T $SRC/board_service_agreement.md "$A/Board Service Agreement - $n.docx" "Board Service Agreement" compact "Director name=$n" "Foundation signer=$FS"
done
$R $T $SRC/board_service_agreement.md "$A/Board Service Agreement - Shawn Krishnan.docx" "Board Service Agreement" compact "Director name=Shawn Krishnan" "Foundation signer=Name: ________________ (Independent Director)"

$R $T $SRC/independence_questionnaire.md "$Q/Independence Questionnaire - Blank.docx" "Independence Questionnaire" compact
for n in "Shawn Krishnan" "Avhan Misra" "Ishaan Ravichander" "Joseph Kalarickal"; do
  $R $T $SRC/independence_questionnaire.md "$Q/Independence Questionnaire - $n.docx" "Independence Questionnaire" compact "Director name=$n"
done

for d in "Governing Documents" "Board Service Agreements" "Independence Questionnaires"; do
  mkdir -p "legal/pdf/$d"
  soffice --headless --convert-to pdf --outdir "legal/pdf/$d" "legal/word/$d"/*.docx >/dev/null 2>&1
done
