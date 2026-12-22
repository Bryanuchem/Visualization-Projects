# Desktop validation

Power BI Desktop opened the semantic model and displayed all four report pages. The initial render confirmed 10,000 tickets, 9,260 resolutions, 84.8% SLA attainment and 4.24/5 CSAT. The subsequent visual revision was reviewed and approved by the project owner in Desktop on December 22, 2026.

The report uses native charts and cards, explicit visual titles, transparent text and native shape fill selectors. The engineer table has ten projections without drill flags, and the service performance page has extra room for its six charts. Final cleanup removes the top-right portfolio labels from all four pages.

The semantic model passes Microsoft's TMDL parser (8 tables, 7 relationships and 72 globally unique measures). There are no unresolved report field references. The separately rendered portfolio PNGs are designed previews, not Power BI Desktop screenshots.

Open Service Desk.pbip from a fresh extracted folder. Do not merge older report directories over this version, since obsolete visual files may remain. Export a PBIX through Power BI Desktop if needed.
