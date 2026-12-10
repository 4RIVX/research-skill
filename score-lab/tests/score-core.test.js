import test from 'node:test';
import assert from 'node:assert/strict';
import { buildImprovementActions, calculateReadiness, calculateWeightedScore, parseCsv, parseRubricLines } from '../score-core.js';
import { COMPETITIONS } from '../rubrics.js';

test('CSV parser preserves quoted commas, escaped quotes, and embedded newlines', () => {
  const rows = parseCsv('name,notes\r\n"A, B","Line one\nLine ""two"""\r\n');
  assert.deepEqual(rows, [{ name: 'A, B', notes: 'Line one\nLine "two"' }]);
});

test('custom rubric parser builds unique ids and requires weights to total 100', () => {
  const criteria = parseRubricLines('Problem fit | 60 | Fit the brief\nProblem fit | 40 | Show user value');
  assert.deepEqual(criteria.map((criterion) => criterion.id), ['problem-fit', 'problem-fit-2']);
  assert.equal(criteria.reduce((sum, criterion) => sum + criterion.weight, 0), 100);
  assert.throws(() => parseRubricLines('Problem fit | 55 | Fit the brief\nQuality | 40 | Verify quality'), /total 100/);
  assert.throws(() => parseRubricLines('Problem fit | zero | Fit the brief'), /positive numeric weight/);
  assert.throws(() => parseRubricLines('Problem fit only'), /must use/);
  assert.throws(() => parseRubricLines(Array.from({ length: 21 }, (_, index) => `Criterion ${index} | 5 | Detail`).join('\n')), /at most 20/);
});

test('published Syntax Squad weights total 100 and calculate a complete local self-assessment', () => {
  const syntax = COMPETITIONS.find((item) => item.id === 'syntax');
  assert.equal(syntax.criteria.reduce((sum, item) => sum + item.weight, 0), 100);
  const ratings = Object.fromEntries(syntax.criteria.map((criterion) => [criterion.id, { rating: '5', evidence: 'source artifact checked' }]));
  const result = calculateWeightedScore(syntax.criteria, ratings);
  assert.equal(result.isComplete, true);
  assert.equal(result.score, 100);
});

test('unknown TCU rubric remains an internal model and uses weighted math without implying official scoring', () => {
  const tcu = COMPETITIONS.find((item) => item.id === 'tcu');
  assert.equal(tcu.model, 'internal');
  assert.match(tcu.modelLabel, /not an official score/i);
  assert.equal(tcu.criteria.reduce((sum, item) => sum + item.weight, 0), 100);
  assert.ok(tcu.criteria.some((criterion) => criterion.id === 'ai-appropriateness'));
  const ratings = Object.fromEntries(tcu.criteria.map((criterion) => [criterion.id, { rating: '3', evidence: 'acceptance test checked' }]));
  assert.equal(calculateWeightedScore(tcu.criteria, ratings).score, 60);
});

test('every configured competition model has unique criteria and weights that total 100', () => {
  for (const competition of COMPETITIONS) {
    assert.equal(competition.criteria.reduce((sum, criterion) => sum + criterion.weight, 0), 100, competition.id);
    assert.equal(new Set(competition.criteria.map((criterion) => criterion.id)).size, competition.criteria.length, competition.id);
  }
});

test('partial rubric ratings do not produce a misleading numeric score', () => {
  const criteria = [{ id: 'one', label: 'One', weight: 60 }, { id: 'two', label: 'Two', weight: 40 }];
  const result = calculateWeightedScore(criteria, { one: { rating: '5', evidence: 'one.test.js' } });
  assert.equal(result.score, null);
  assert.equal(result.isComplete, false);
  assert.deepEqual(result.missingIds, ['two']);
  assert.deepEqual(result.missingRatingIds, ['two']);
  assert.deepEqual(result.missingEvidenceIds, ['two']);
});

test('complete ratings without criterion evidence do not return a numeric score', () => {
  const criteria = [{ id: 'one', label: 'One', weight: 60 }, { id: 'two', label: 'Two', weight: 40 }];
  const result = calculateWeightedScore(criteria, { one: { rating: '5' }, two: { rating: '4' } });
  assert.equal(result.score, null);
  assert.deepEqual(result.missingRatingIds, []);
  assert.deepEqual(result.missingEvidenceIds, ['one', 'two']);
});

test('weighted score rejects malformed rubrics and invalid weights', () => {
  assert.throws(() => calculateWeightedScore([], {}), /At least one criterion/);
  assert.throws(() => calculateWeightedScore([{ id: 'only', weight: 70 }], { only: 5 }), /total 100/);
  assert.throws(() => calculateWeightedScore([{ id: 'only', weight: 0 }], { only: 5 }), /positive numeric weight/);
});

test('readiness requires evidence artifacts and rejects non-web URLs', () => {
  const criteria = [{ id: 'fit', label: 'Fit', weight: 100 }];
  const project = {
    problemStatement: 'Problem',
    summary: 'Solution',
    repositoryUrl: 'javascript:alert(1)',
    deploymentUrl: 'https://demo.example',
    documentationUrl: 'https://docs.example',
    screenshotUrls: 'https://image.example/screenshot.png',
    testEvidence: 'Unit test command ran',
    securityEvidence: 'No secrets in client',
    aiApproach: 'Not used; deterministic rules',
  };
  const incomplete = calculateReadiness(project, criteria, { fit: { rating: '4', evidence: '' } });
  assert.equal(incomplete.checks.find((check) => check.id === 'repository').passed, false);
  assert.equal(incomplete.checks.find((check) => check.id === 'criteria').passed, false);
  assert.equal(incomplete.isReady, false);

  project.repositoryUrl = 'https://github.com/example/project';
  project.screenshotUrls = 'not a URL';
  const missingScreenshot = calculateReadiness(project, criteria, { fit: { rating: '4', evidence: 'tests/unit/fit.test.js' } });
  assert.equal(missingScreenshot.checks.find((check) => check.id === 'screenshots').passed, false);

  project.screenshotUrls = 'https://image.example/screenshot.png';
  const complete = calculateReadiness(project, criteria, { fit: { rating: '4', evidence: 'tests/unit/fit.test.js' } });
  assert.equal(complete.isReady, true);
});

test('recommendations call out weak dimensions and missing evidence separately', () => {
  const actions = buildImprovementActions(
    [{ id: 'fit', label: 'Problem fit' }, { id: 'tests', label: 'Testing' }],
    { fit: { rating: '1', evidence: 'README claim only' }, tests: { rating: '4', evidence: '' } },
  );
  assert.ok(actions.some((action) => action.includes('Strengthen “Problem fit”')));
  assert.ok(actions.some((action) => action.includes('Add traceable evidence for “Testing”')));
});