# Service Desk Operations Intelligence

**Bryan Nwenneamaka Uche-Melekwe** · Power BI · Power Query · DAX

A service desk missed its 90% resolution target in every one of the 24 months I looked at. Where should the manager start?

I analysed 10,000 simulated support tickets across 50 accounts and 20 engineers. **High-priority tickets made up 20.5% of resolved tickets and accounted for 46.0% of missed deadlines.** In that queue, 34.2% missed their deadline, compared with 10.4% across all other priorities combined. I’d start by reviewing how the team triages and hands off high-priority cases.

[Case study](CASE_STUDY.md) · [Data](data/) · [Open the project](#open-the-project) · [Verify the results](#verify-the-results)

[![Executive overview of ticket volume, service levels and unresolved cases](Portfolio%20assets/01-Executive-Overview.png)](Portfolio%20assets/01-Executive-Overview.png)

*Portfolio preview based on the same simulated data as the report. The four links below open full-size previews.*

## Four decisions, four views

| View | What it answers |
| --- | --- |
| **Executive Overview** | How much demand came in, how was it handled, and what remained unresolved? |
| **Service Performance** | Which priorities and accounts are missing target, and where should operations investigate? |
| **Client Insight** | Which accounts use support most, how do they rate it, and which contracts are material? |
| **Engineer Performance** | How is work distributed, and which outcomes merit a closer look after checking case mix? |

## What the synthetic data shows

- **84.75%** met SLA among **9,260 resolved tickets**. The original 84.87% included unresolved records with a populated SLA flag; those are excluded here.
- High priority represented **20.5%** of resolved volume but **46.0%** of misses: 650 misses in 1,900 resolved high-priority tickets. Investigate that queue first. The dataset does not establish causes.
- Not one of the 24 intake months reached the **90% illustrative** benchmark.
- **42.69% strict FCR**, or 3,953 of 9,260 resolved tickets, vs 4,999 when using the source flag alone. The stricter definition avoids counting reopened/escalated events as first-contact resolution.

## Model and denominators

- **Grain:** one row per ticket; single-direction client, engineer and calendar relationships. The active date is opened date. Resolved outcome time series are open-month cohorts, not close-month throughput.
- **SLA:** count resolved rows with an SLA flag; a miss is a false flag on an eligible row. The source flag agrees with recorded resolution duration vs target. The 90% line is a scenario benchmark; it is not a signed SLA. Breach annotations are on the resolved miss cohort; they are synthetic labels, not verified causal attribution.
- **Resolution and CSAT:** resolved only. CSAT ignores blank ratings; rated sample size is shown in the engineer detail. Slow client P90 is screened to at least 30 resolved tickets; CSAT comparison uses at least 20 rated resolutions. P90 is hours, not the single worst ticket.
- **Backlog:** source-status snapshot of open and pending tickets aged over seven days as at June 22, 2026. Filtering older opened cohorts is not reconstruction of a historical queue.
- **Quality:** FCR = source first-contact flag, one interaction, no reopen, no escalation, among resolved. Reopen rate uses resolved tickets; escalation rate uses all tickets. These fields were simulated separately and are not observed behaviors.
- **Contract book:** sum monthly rates for clients with tickets in the selected cohort; annualized value is 12× monthly. Neither value is recognized or historical revenue. Client rankings are volume-, tail- or value-based as labeled. Engineer view is for coaching and workload investigation, not a league table.
- **Reproduction:** the six original CSVs and processed ticket CSV are in `data/`. Quality is a one-to-one ticket join; the breach file is a left join using the original named `sla_breach_analysis.csv`, not the alternate derivation. No synthetic assumptions were silently copied into real claims. `python audit.py` checks the data, snapshots, field bindings, page links and expected totals without Power BI.

## Open the project

1. [Download the repository ZIP](https://github.com/Bryanuchem/Visualization-Projects/archive/refs/heads/main.zip), extract it and navigate to `PowerBI/Service-Desk`. Keep the report, semantic model and project file together.
2. In a current Windows Power BI Desktop, open **Service Desk.pbip**. Use a release with Power BI Project and PBIR support; if your release requires preview toggles, enable the project save format and enhanced report format under Options.
3. Select **Refresh** for the bundled demo snapshot. Its four import queries contain the snapshot, so you do not need to recreate an old Downloads path or configure credentials. Older Power BI Desktop builds may not understand the report format.
4. Verify the four tabs and baseline in **Data checks.json**. Follow page buttons in reading mode, or Ctrl+click in Desktop edit mode. Shared slicers use open year, open month, priority and category. Client contract and engineer team slicers are page-specific. Clear filters to return to the baseline.
5. To create a single-file copy, choose **File → Save as → .pbix**.

## Verify the results

From the project folder, run the following command with Python 3. The script uses the standard library.

```bash
python audit.py
```

Compare the output with [Data checks.json](Data%20checks.json). The audit checks the bundled data and report definitions. The project was opened in Windows Power BI Desktop and the corrected four-page layout was reviewed by the project owner. See [Desktop validation](DESKTOP_VALIDATION.md). The static audit does not replace refresh and interaction testing.
