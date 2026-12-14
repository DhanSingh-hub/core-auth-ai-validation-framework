---
mode: agent
description: Standard ATL105 2026-5 full-run defect validation of an AI delivery (request level) - per-BR Defect_Report, total_Consildated_BR_Defect and complete_Defect_Report (MD + HTML)
---

# ATL105 2026-5 full-run defect validation - standard run

Run the standard ATL105 full-run defect validation for the delivery folder
`${input:delivery:full path of the delivery folder, e.g. ...\regression-artifact-validator\Full-run-11_Dec}`.

Read [ATL105_Full_Run_Validation_Prompt.md](../../regression-artifact-validator/ATL105_Full_Run_Validation_Prompt.md) and
execute the chat prompt of its section 2, with `<DELIVERY_FOLDER>` set to that folder. Follow sections 3 to 7 of the same
file exactly: scope, standard procedure, defect format standard, defect gates and acceptance checklist. That file is the
single source of the prompt; do not use an older copy of these instructions. Work in this session; do not launch
sub-agents.
