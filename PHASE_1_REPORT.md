# Phase 1 report — partner rules and public sub-scores

**Phase 0 remains accepted as-is.** Per the task instruction, no full leaderboard pages were captured and no new screenshots were taken.

## A) Partner PromptWars rules

The account initiative inventory contains 11 partner PromptWars listings. Ten show a current state; `PromptWars x UDTech India` has no current round state, so its registration state remains uncertain. The event-by-event capture is saved in [`evidence/rubric/partner-events-evaluation-rules.md`](evidence/rubric/partner-events-evaluation-rules.md).

- **Directly observed score panels:** Codex Monarch and GDG on-Campus PSG iTech showed six parameter names, but neither showed impact tiers or numeric weights.
- **Attempt counts directly observed:** Codex Monarch shows 2/2; GDG on-Campus PSG iTech shows 2/2 (Attempt 1 scored, Attempt 2 failed); Sphoorthy shows a one-attempt quota with no score displayed.
- **Which attempt counts:** The Codex page selected/displayed Attempt 2 but did not state a general best/latest/final policy. GDG retained Attempt 1's score after Attempt 2 failed; no general policy was shown. Syntax Squad's attempt-selection rule was not found.
- **Other partner events:** Evaluation dimensions, impact tiers, attempt caps, and selection policies are marked unknown where no event-specific evidence was available; rules from PromptWars Virtual were not copied over.
- **Seventh parameter:** No reviewed partner event page directly confirmed a seventh parameter. Google Services usage appears as a seventh-factor lead in the Virtual explainer and a Parul University/Nexora participant article; whether the latter is the account's NEXORA initiative is unverified. These caveats are documented in the rubric file.

## B) Public score records

Appended **18 sourced public attempt/score rows** to [`data/subscores.csv`](data/subscores.csv), bringing the file to **33 data rows**. The public sources include participant LinkedIn posts and project READMEs; every such row is labeled `CLAIMED`, not platform-verified. **Twelve** of the added rows include both Code Quality and Problem Statement Alignment values; the other six are partial and leave unavailable fields blank. Google Services scores are recorded in notes because the existing CSV schema has only the six named dimensions.

### Public sources added

- Manish Yadav — CarbonWise, Challenge 3: [LinkedIn](https://www.linkedin.com/posts/manish-yadav-483613323_buildwithai-promptwarsvirtual-reactjs-activity-7471078871610626048-i33m)
- Hithaishi S P — VoteQuest, Challenge 2: [LinkedIn](https://www.linkedin.com/posts/hithaishi-s-p-192a0a244_promptwarsvirtual-buildwithai-promptwarsvirtual-activity-7459602191377600512-HxCe)
- Kunal Pawar — Nexora, Parul University: [article](https://medium.com/@kunalpawar3579/welcome-to-the-new-era-of-building-65ceb0d7d51d)
- Anunay Singh — AegisBridge, Hoollow, Attempts 1–2: [LinkedIn](https://www.linkedin.com/posts/theanunay_promptwars-googleantigravity-geminiapi-activity-7535335553580384257-ASk3)
- SHYJO JOSE — Challenge 2: [LinkedIn](https://www.linkedin.com/posts/shyjo-jose-b90993145_promptwars-intentdrivendevelopment-ai-activity-7456343170944032768-0gx0)
- EcoPilot — VYOM NMIET: [repository README](https://github.com/chinmaymeshram1-wq/promptwar)
- PrashantDevX — Vayu, Challenge 6: [repository README](https://github.com/PrashantDevX/Vayu_Hack2Skill)
- SK Firdous Ali — FIFA FanConnect, Challenge 4: [LinkedIn](https://www.linkedin.com/posts/sk-firdous-ali-b8ba92379_buildwithai-promptwars-googlefordevelopers-activity-7498036686216417280-95Kr)
- Saswat Kumar — StadiumAI Copilot, Challenge 4: [LinkedIn](https://www.linkedin.com/posts/saswat-kumar-464975290_hack2skill-promptwars-promptwarschallenge-activity-7502780589473746945-Va_1)
- Abhinav Khedwal — Blaugrana Vision, Challenge 4: [LinkedIn](https://www.linkedin.com/posts/abhinav-khedwal-1a9611386_promptwars-buildwithai-googlefordevelopers-activity-7499003607330234368-1cWL)
- Pranav Doshi — ArenaOS AI, Challenge 4, Attempts 1–3: [LinkedIn](https://www.linkedin.com/posts/pranav-doshi-og_genai-promptwars-fifa2026-activity-7493692130742341632-BMld)
- Shreyansh Gupta — PromptWars Virtual Challenge 1, Physical Event Experience: [LinkedIn](https://www.linkedin.com/posts/shreyanshgupta205_iitmadras-hack2skill-google-activity-7501536826827055104-wGLK)
- Amardeep — ElectionGuide, Challenge 2: [LinkedIn](https://www.linkedin.com/posts/amardeep-1810561b4_electionguide-your-civic-education-assistant-activity-7459534734726041600-lGbk)
- Krishna Thakur — Greenproach, Challenge 3: [LinkedIn](https://www.linkedin.com/posts/krishnanirajthakur_buildwithai-promptwarsvirtual-challenge3-activity-7470474060360015872-Hcm8)
- Arsalan Shaikh — PromptWars Main Challenge, specific edition/vertical not stated: [LinkedIn](https://www.linkedin.com/posts/arsalanshaikh123_promptwars-googlefordevelopers-hack2skill-activity-7472617516389797888-ePcR)

`data/subscores.csv` also retains the 14 directly observed account score rows labeled `VERIFIED` and the existing user-provided LifeBridge row labeled `CLAIMED` without a source URL. Public post/README values remain participant-reported and were not treated as verified Hack2skill evaluator records.

## Verification

- The CSV was parsed after the update: 33 data rows (14 `VERIFIED`, 19 `CLAIMED`), 12 added public rows with both high-impact scores, 6 partial public rows, no duplicate attempt keys, and all 18 new public rows have source URLs. The single missing source URL is the pre-existing LifeBridge claim from task context.
- The partner-rules file was checked against the 11 account initiative entries; no leaderboard data or screenshot files were added.
- No tests were run; this phase produced research documentation and a CSV dataset only.