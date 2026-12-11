# vinaybhadane/CuraCircle.AI

1. **Leaderboard context:** Vinay S. Bhadane has Challenge 4 score **97.78** and Challenge 9 score **97.40**; CuraCircle is for a different PromptWars event, so neither score applies to it.
2. **Stack and layout:** Next.js/TypeScript app with Firebase Auth/Admin, Firestore, Gemini and Vercel routes. README describes user/patient/family roles, API routes, Firestore storage and scheduler endpoint; no detailed source tree in README.
3. **AI:** Gemini extracts medication data/times from prescription uploads; user must review before saving. API failure/missing key/unreadable file yields an error and creates no medicines; manual editing remains available.
4. **Tests:** README specifies `npm test`, `tsc --noEmit`, build, HTTP verification and optional Firestore-emulator integration; it gives no test count, coverage percentage or e2e-browser suite. Tests not run here.
5. **Automation and types:** TypeScript compiler check and Vercel deployment are documented; no CI workflow, strictness flag, formatter or lint configuration was confirmed in the README.
6. **Security:** Firebase Google ID token verification, verified-email/provider checks, ownership/role authorization, 5 MB upload limit, server-side secrets and atomic Firestore lease/commit are described. No `SECURITY.md` or HTTP security-header policy found in README.
7. **Accessibility:** No axe, skip link, ARIA, contrast or Lighthouse claims found in the reviewed README.
8. **Efficiency:** Dashboard polling stops in inactive tabs; query scopes are limited; one-minute scheduler calls use persisted schedules rather than recurring AI. No bundle-size or lazy-loading claim.
9. **Docs/evidence:** README is deployment/operations focused and unusually explicit about failure states and limitations (temporary files cannot be recovered; email delivery is not exactly-once; closed-site reminders require an external scheduler). No rubric/evidence table.
10. **Google services:** Google sign-in/Firebase Auth, Firebase Admin, Firestore and Gemini; deployed on Vercel, with Brevo/SMTP optional for email.
11. **Git history:** 9 commits, 1 remote branch; first and latest commit 2026-11-16.
12. **PromptWars clue/red flags:** README quote: “Designed for PromptWars x Catalyst.” This is a different event than the leaderboard challenges; medication handling, durable writes and identity boundaries deserve careful review, but no code was executed.