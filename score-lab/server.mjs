import { createReadStream } from 'node:fs';
import { stat } from 'node:fs/promises';
import { createServer } from 'node:http';
import { extname, relative, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const projectRoot = resolve(fileURLToPath(new URL('..', import.meta.url)));
const port = Number(process.env.PORT ?? 4173);
const allowedReferenceFiles = new Set([
  'leaderboard-database.csv',
  'participant-database.csv',
  'repository-database.csv',
  'scoring-methodologies.md',
  'research-case-studies.md',
  'repository-reverse-engineering.md',
  'competitive-intelligence.md',
]);

const contentTypes = new Map([
  ['.css', 'text/css; charset=utf-8'],
  ['.csv', 'text/csv; charset=utf-8'],
  ['.html', 'text/html; charset=utf-8'],
  ['.js', 'text/javascript; charset=utf-8'],
  ['.json', 'application/json; charset=utf-8'],
  ['.md', 'text/markdown; charset=utf-8'],
  ['.mjs', 'text/javascript; charset=utf-8'],
  ['.svg', 'image/svg+xml'],
]);

function sendText(response, statusCode, text) {
  response.writeHead(statusCode, {
    'Content-Type': 'text/plain; charset=utf-8',
    'X-Content-Type-Options': 'nosniff',
    'Cache-Control': 'no-store',
  });
  response.end(text);
}

function resolveAllowedFile(pathname) {
  if (pathname === '/') return { redirect: '/score-lab/' };
  const decodedPath = decodeURIComponent(pathname).replaceAll('\\', '/');
  if (!decodedPath.startsWith('/score-lab/') && decodedPath !== '/score-lab' && !decodedPath.startsWith('/references/')) {
    return null;
  }

  const target = resolve(projectRoot, `.${decodedPath}`);
  const relativePath = relative(projectRoot, target);
  const normalizedRelativePath = relativePath.replaceAll('\\', '/');
  const isAllowedScoreLabFile = normalizedRelativePath === 'score-lab' || normalizedRelativePath.startsWith('score-lab/');
  const isAllowedReferenceFile = normalizedRelativePath.startsWith('references/')
    && allowedReferenceFiles.has(normalizedRelativePath.slice('references/'.length))
    && !normalizedRelativePath.slice('references/'.length).includes('/');
  if (
    relativePath === '..'
    || relativePath.startsWith(`..${sep}`)
    || relativePath.includes(`${sep}.git${sep}`)
    || (!isAllowedScoreLabFile && !isAllowedReferenceFile)
  ) {
    return null;
  }
  return target;
}

const server = createServer(async (request, response) => {
  if (request.method !== 'GET' && request.method !== 'HEAD') {
    sendText(response, 405, 'Method not allowed.');
    return;
  }

  let pathname;
  try {
    pathname = new URL(request.url ?? '/', 'http://127.0.0.1').pathname;
  } catch {
    sendText(response, 400, 'Invalid request URL.');
    return;
  }

  let target;
  try {
    target = resolveAllowedFile(pathname);
  } catch {
    sendText(response, 400, 'Invalid path.');
    return;
  }

  if (target === null) {
    sendText(response, 404, 'Not found.');
    return;
  }
  if (typeof target === 'object' && target.redirect) {
    response.writeHead(302, { Location: target.redirect, 'Cache-Control': 'no-store' });
    response.end();
    return;
  }

  try {
    const fileInfo = await stat(target);
    const filePath = fileInfo.isDirectory() ? resolve(target, 'index.html') : target;
    const finalInfo = fileInfo.isDirectory() ? await stat(filePath) : fileInfo;
    if (!finalInfo.isFile()) {
      sendText(response, 404, 'Not found.');
      return;
    }

    response.writeHead(200, {
      'Content-Length': finalInfo.size,
      'Content-Type': contentTypes.get(extname(filePath).toLowerCase()) ?? 'application/octet-stream',
      'Cache-Control': 'no-cache',
      'Content-Security-Policy': "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'self'",
      'Referrer-Policy': 'no-referrer',
      'X-Content-Type-Options': 'nosniff',
      'X-Frame-Options': 'DENY',
    });

    if (request.method === 'HEAD') {
      response.end();
      return;
    }
    createReadStream(filePath).pipe(response);
  } catch {
    sendText(response, 404, 'Not found.');
  }
});

server.listen(port, '127.0.0.1', () => {
  console.log(`Competition Score Lab listening at http://127.0.0.1:${port}/score-lab/`);
});