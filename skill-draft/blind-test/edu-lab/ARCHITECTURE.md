# Architecture

`src/domain.mjs` validates the bounded equation inputs and computes points; `public/app.js` renders the accessible graph and text result; `server.mjs` serves static files locally with restrictive response headers. No model or third-party service is used.