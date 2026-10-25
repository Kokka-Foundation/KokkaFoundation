#!/bin/bash
# Build every legal document as branded .docx + .pdf
set -e
R="python3 $(dirname "$0")/render_legal.py"
cd "$(dirname "$0")/.."
T=brand/templates/foundation-governance.docx
FS="Shawn Krishnan, Founding Director"
$R $T legal/board_service_agreement.md "legal/Board Service Agreement - Kokka Foundation.docx" "Board Service Agreement" compact "Foundation signer=$FS"
for n in "Avhan Misra" "Ishaan Ravichander" "Joseph Kalarickal"; do
  $R $T legal/board_service_agreement.md "legal/Board Service Agreements/Board Service Agreement - $n.docx" "Board Service Agreement" compact "Director name=$n" "Foundation signer=$FS"
done
$R $T legal/board_service_agreement.md "legal/Board Service Agreements/Board Service Agreement - Shawn Krishnan.docx" "Board Service Agreement" compact "Director name=Shawn Krishnan" "Foundation signer=Name: ________________ (Independent Director)"
mkdir -p "legal/Independence Questionnaires"
$R $T legal/independence_questionnaire.md "legal/Independence Questionnaire - Kokka Foundation.docx" "Independence Questionnaire" compact
for n in "Shawn Krishnan" "Avhan Misra" "Ishaan Ravichander" "Joseph Kalarickal"; do
  $R $T legal/independence_questionnaire.md "legal/Independence Questionnaires/Independence Questionnaire - $n.docx" "Independence Questionnaire" compact "Director name=$n"
done
$R $T legal/conflict_of_interest_policy.md "legal/Conflict of Interest Policy - Kokka Foundation.docx" "Governing document"
$R $T legal/partnership_framework.md "legal/Partnership Framework - Kokka Foundation.docx" "Governing document"
for d in legal "legal/Board Service Agreements" "legal/Independence Questionnaires"; do
  soffice --headless --convert-to pdf --outdir "$d" "$d"/*.docx >/dev/null 2>&1
done
