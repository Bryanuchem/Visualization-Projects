# Service Desk Operations Intelligence
**Bryan Nwenneamaka Uche-Melekwe • Power BI, Power Query and DAX**

## The problem
How does an IT service desk manager move from “we’re missing target” to a queue worth investigating? A headline SLA score does not show whether the problem sits with a priority group, an account or a workload imbalance. The simulated exports also assigned SLA and resolution fields to some open or pending records. Using them uncritically would count outcomes on tickets that weren’t resolved.

## The solution
I modeled 10,000 simulated tickets across 50 accounts and 20 engineers. I joined the ticket-quality and breach-label inputs at ticket grain, then built four views around operational decisions: demand and snapshot status; SLA and resolution; client volume, contract mix and satisfaction; and engineering workload and outcomes. I filtered outcome KPIs to resolved tickets, excluded escalated and reopened records from first-contact resolution, and kept contract value separate from recognized revenue. The report includes an editable project and a reproducible snapshot.

## What the data showed

| Finding | Why it matters |
| --- | --- |
| **84.75% SLA attainment** (7,848 of 9,260 eligible resolutions), against an illustrative **90%** target | The operation missed the scenario target in every monthly intake cohort. |
| High-priority tickets were **20.5% of resolved volume** (1,900 of 9,260) and **46.0% of misses** (650 of 1,412) | I would investigate this queue first, starting with case mix, triage and handoffs rather than assuming the cause. |
| **42.69% strict first-contact resolution** (3,953 of 9,260) versus **53.98%** using the first-contact flag alone | An apparently resolved ticket can still be escalated or reopened. Checking those flags changes the headline metric. |
| **740 unresolved tickets** at the source snapshot (445 pending and 295 open) | Enough to inspect case age and priority. It is not a live count or reconstructed month-end backlog. |

## Limits
This is a synthetic portfolio case study, not client work or evidence of a real team’s outcomes. Breach reasons and workflow-quality flags were simulated. They support examples of investigation, not causal attribution. All monthly charts use ticket-open cohorts. Use `README.md` for the model, dataset and verification instructions.
