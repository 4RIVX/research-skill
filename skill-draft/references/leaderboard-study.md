# Leaderboard evidence and study protocol

## What the repository currently supports

- **Challenge 6 leaderboard snapshot — VERIFIED in prior read-only browser capture:** ten displayed totals are 98.80, 98.78, 98.77, 98.75, 98.74, 98.73, 98.70, 98.69, 98.67, and 98.66. Treat them as manual-inclusive per the user's prior instruction, not AI-only scores.
- **Person/repo links:** two A-grade matches (Bishal Roy/AirWise; Joe Daniel/Breathwise), three C candidates (Samudyatha K Bhat/AirAlly; Thakur Sahil Salaria/SaafSaans; Shivansh Katiyar/airwise), and five top-ten names with no qualifying repo link (Mohit Kumar, Arjun krishnan, swarit Sharma, Sara Sinha, Ajit Sharma). C/unranked repo scores are not attributed to those participants.
- Public Challenge 6 projects also exist without a confirmed top-ten/score link. Treat them as design examples only—not as lower-ranked comparators.
- **Manual evidence:** AirWise has a public Challenge 6 video; Breathwise's repo submission guide says its video is pending; other profiles/posts have no confirmed video links in this review. A live link is not proof every provider path works.
- **Rubric:** current Challenge 6 page shows required GenAI and video, top-400 display, but no current form/attempt fields. The earlier account capture recorded three attempts/six fields; selection policy/manual weights are UNKNOWN.

## Search and match protocol

1. Save the exact leaderboard row/name/score/capture date from the logged-in page, read-only.
2. Search the exact name plus `PromptWars`, `Challenge 6`, and distinctive brief terms; vary ordering/initials only when supported by a public profile.
3. Open candidate GitHub profile, repository README/docs, and public post. Require evidence for both participant identity and event/challenge before grade A.
4. Use **B** for same person and another PromptWars event; **C** for a plausible identity/topic/event lead that is not fully proven; **NA/Not found** when no qualifying candidate. Don't match on common name + topic alone.
5. Keep displayed participant score separate from repo association and AI/manual score. Score evidence can be VERIFIED while repo link grade remains C.
6. Record query/source/checks for each unresolved person. “Not found” means nothing qualifying was confirmed in the listed checks, not that no public/private repo exists.

## Score and cause discipline

- Challenge 6 `98.x` totals are not treated as AI-only totals. Don't compare them against other challenge totals or use them to train a cross-challenge score model.
- Within a challenge, order may be documented, but do not claim a feature caused rank without same-challenge, comparable repo evidence and enough observations.
- The 14-row fitted weights (Alignment .32, Code Quality .24, Security .17, Efficiency .11, Testing .08, Accessibility .08; fit error .06, held-out error .24) are **FIT** only, not the regular-event rubric; see `references/evidence-and-caveats.md` for limits.
- **UNKNOWN:** how many rubric parameters are manually scored, attempt selection, manual weights, and why two adjacent contestants differ.
- User-supplied reports of CQ 100 for LegalLens, Anubandh and ClauseGuard are **CLAIMED** and belong to the excluded Exclusive Edition cohort; do not include those repos in challenge-repo comparisons.

## Evidence labels

Use VERIFIED for a directly captured page, source file, run, metadata field or passing command; CLAIMED for README/post/test-number claims; FIT for small-sample estimates; INFERRED for cautious synthesis; HYPOTHESIS for an untested causal idea; STANDARD for engineering practice; UNKNOWN where checks did not establish the fact. Include URLs/paths and dates.