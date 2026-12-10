import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const repositoryRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const skillPath = path.join(repositoryRoot, 'SKILL.md');

function fail(message) {
  console.error(`Skill validation failed: ${message}`);
  process.exitCode = 1;
}

function readScalar(value) {
  const trimmed = value.trim();
  if (trimmed.startsWith('"') && trimmed.endsWith('"')) {
    return JSON.parse(trimmed);
  }
  if (trimmed.startsWith("'") && trimmed.endsWith("'")) {
    return trimmed.slice(1, -1).replaceAll("''", "'");
  }
  return trimmed;
}

if (!fs.existsSync(skillPath)) {
  fail('SKILL.md is missing from the package root.');
  process.exit(1);
}

const contents = fs.readFileSync(skillPath, 'utf8');
const frontmatter = contents.match(/^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/);
if (!frontmatter) {
  fail('SKILL.md must begin with YAML frontmatter.');
  process.exit(1);
}

const nameValue = frontmatter[1].match(/^name:\s*(.+)$/m)?.[1];
const descriptionValue = frontmatter[1].match(/^description:\s*(.+)$/m)?.[1];
if (!nameValue || !descriptionValue) {
  fail('YAML frontmatter must define both name and description.');
  process.exit(1);
}

let name;
let description;
try {
  name = readScalar(nameValue);
  description = readScalar(descriptionValue);
} catch {
  fail('Skill frontmatter contains an invalid quoted scalar.');
  process.exit(1);
}

const directoryName = path.basename(repositoryRoot);
if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(name) || name.length > 64) {
  fail(`Skill name must be lowercase kebab-case and at most 64 characters: ${name}`);
}
if (name !== directoryName) {
  fail(`Skill name "${name}" must match package directory "${directoryName}".`);
}
if (description.length < 1 || description.length > 1024) {
  fail('Skill description must contain between 1 and 1,024 characters.');
}

const localLinks = [...contents.matchAll(/\[[^\]]+\]\(([^)]+)\)/g)]
  .map((match) => match[1].trim().split(/\s+/)[0].replace(/^<|>$/g, ''))
  .filter((target) => target && !/^(?:[a-z][a-z\d+.-]*:|\/\/|#)/i.test(target));

for (const link of localLinks) {
  let linkPath;
  try {
    linkPath = decodeURIComponent(link.split(/[?#]/, 1)[0]);
  } catch {
    fail(`Local link has invalid URL encoding: ${link}`);
    continue;
  }
  const absolutePath = path.resolve(path.dirname(skillPath), linkPath);
  const relativePath = path.relative(repositoryRoot, absolutePath);
  if (relativePath.startsWith('..') || path.isAbsolute(relativePath)) {
    fail(`Local link points outside the repository: ${link}`);
  } else if (!fs.existsSync(absolutePath)) {
    fail(`Local link target does not exist: ${link}`);
  }
}

if (process.exitCode !== 1) {
  console.log(`Skill package valid: ${name}; ${localLinks.length} local links checked.`);
}