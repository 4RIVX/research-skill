# Security notes

- The starter sends no network requests and contains no credentials (**VERIFIED by source inspection**).
- `.env.example` contains only `DEMO_MODE=true`; do not commit a real `.env` file.
- If a backend is introduced, validate request size and fields, keep keys server-side, bound timeouts, sanitize rendered output, and document retention.
- No audit result is claimed until `npm run audit` has been run and its output recorded (**NOT RUN in this template**).