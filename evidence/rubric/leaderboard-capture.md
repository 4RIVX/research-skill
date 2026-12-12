# PromptWars Virtual — leaderboard capture

- **Captured:** 2026-12-12
- **Source:** https://hack2skill.com/event/pwvirtual1/dashboard/leaderboard
- **Evidence status:** The first visible page of each of the six challenge leaderboards was read in the logged-in browser. `data/leaderboard.csv` contains the first ten displayed rows per challenge, 60 rows total. A leaderboard screenshot was not successfully persisted to this project.

## Coverage and limits

- **Challenges present:** 01–06. Challenge 07 was not live, so no leaderboard was available for it.
- **Captured:** Ranks/rows visible on page 1 only, with each table set to 10 rows per page.
- **Not captured:** Remaining leaderboard pages and all rows beyond page 1. This file must not be described as a full leaderboard export.
- **Pagination ambiguity:** The leaderboard page says “only the top 400 participants scores will be displayed on the leaderboard,” while the Challenge 6 table shows 6,041 pages at 10 rows per page. These page controls and the top-400 notice conflict; the site did not explain the discrepancy. No attempt was made to automate or bulk-download the remaining pages.
- **Names/scores:** Copied as displayed, including ties and the original capitalization. The `page` column in the CSV is `1` for every recorded row.

## Challenge 6 top three cross-check

The table showed Samudyatha K Bhat — 98.80; Bishal Roy — 98.78; Thakur Sahil Salaria — 98.77. These match the first three Challenge 6 rows in `data/leaderboard.csv`.