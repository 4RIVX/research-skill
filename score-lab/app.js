import { buildImprovementActions, calculateReadiness, calculateWeightedScore, parseCsv, parseRubricLines } from './score-core.js';
import { COMPETITIONS, REFERENCE_CASES } from './rubrics.js';

const WORKSPACE_KEY = 'competition-score-lab.workspace.v1';
const HISTORY_KEY = 'competition-score-lab.history.v1';
const MAX_HISTORY = 40;
const DEFAULT_CUSTOM_CRITERIA_TEXT = 'Problem alignment | 25 | Map solution features to the explicit brief.\nFunctionality | 20 | Demonstrate the complete primary workflow.\nInnovation | 20 | Show what is distinct and useful.\nTechnical quality | 15 | Provide testing, reliability, security, and performance evidence.\nUser experience | 10 | Make the product accessible and understandable.\nPresentation readiness | 10 | Make the project easy to review and reproduce.';

const fieldIds = [
  'projectName',
  'problemStatement',
  'summary',
  'repositoryUrl',
  'deploymentUrl',
  'documentationUrl',
  'screenshotUrls',
  'architecture',
  'aiApproach',
  'testEvidence',
  'securityEvidence',
];

const projectElements = Object.fromEntries(fieldIds.map((id) => [id, document.getElementById(fieldIdToDomId(id))]));

function fieldIdToDomId(name) {
  const ids = {
    projectName: 'project-name',
    problemStatement: 'problem-statement',
    summary: 'project-summary',
    repositoryUrl: 'repository-url',
    deploymentUrl: 'deployment-url',
    documentationUrl: 'documentation-url',
    screenshotUrls: 'screenshot-urls',
    architecture: 'architecture',
    aiApproach: 'ai-approach',
    testEvidence: 'test-evidence',
    securityEvidence: 'security-evidence',
  };
  return ids[name];
}

function readStoredJson(key, fallback) {
  try {
    const parsed = JSON.parse(localStorage.getItem(key) ?? 'null');
    return parsed ?? fallback;
  } catch {
    return fallback;
  }
}

const storedWorkspace = readStoredJson(WORKSPACE_KEY, {});
const defaultCustom = COMPETITIONS.find((item) => item.id === 'custom');
const state = {
  competitionId: COMPETITIONS.some((item) => item.id === storedWorkspace.competitionId)
    ? storedWorkspace.competitionId
    : 'tcu',
  project: { ...(storedWorkspace.project ?? {}) },
  ratingsByCompetition: { ...(storedWorkspace.ratingsByCompetition ?? {}) },
  customDefinition: {
    ...defaultCustom,
    criteria: [...defaultCustom.criteria],
    criteriaText: DEFAULT_CUSTOM_CRITERIA_TEXT,
    ...(storedWorkspace.customDefinition ?? {}),
  },
};
let history = readStoredJson(HISTORY_KEY, []);
if (!Array.isArray(history)) history = [];

const research = {
  leaderboard: [],
  participants: [],
  repositories: [],
  scoringText: '',
  caseStudiesText: '',
  loaded: false,
  failures: [],
};

function currentCompetition() {
  if (state.competitionId === 'custom') return state.customDefinition;
  return COMPETITIONS.find((item) => item.id === state.competitionId) ?? COMPETITIONS[0];
}

function rubricSignature(competition = currentCompetition()) {
  return JSON.stringify({
    name: competition.name,
    challenge: competition.challenge,
    model: competition.model,
    sourceUrl: competition.sourceUrl,
    criteria: competition.criteria.map(({ id, label, weight, description }) => ({ id, label, weight, description })),
  });
}

function currentRatings() {
  return state.ratingsByCompetition[state.competitionId] ?? {};
}

function hasPendingCustomEdits() {
  if (state.competitionId !== 'custom') return false;
  const definition = state.customDefinition;
  return document.getElementById('custom-event-name').value.trim() !== definition.name
    || document.getElementById('custom-challenge-name').value.trim() !== definition.challenge
    || document.getElementById('custom-weight-model').value !== definition.model
    || document.getElementById('custom-source-url').value.trim() !== definition.sourceUrl
    || document.getElementById('custom-criteria-lines').value !== definition.criteriaText;
}

function escapeHtml(value) {
  return String(value ?? '').replace(/[&<>"']/g, (character) => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    "'": '&#39;',
  })[character]);
}

function safeWebUrl(value) {
  if (typeof value !== 'string' || value.trim() === '') return null;
  try {
    const url = new URL(value.trim());
    return url.protocol === 'https:' || url.protocol === 'http:' ? url.href : null;
  } catch {
    return null;
  }
}

function safeLink(url, label, className = '') {
  const href = safeWebUrl(url);
  if (!href) return '';
  return `<a${className ? ` class="${escapeHtml(className)}"` : ''} href="${escapeHtml(href)}" target="_blank" rel="noopener noreferrer">${escapeHtml(label)} <span aria-hidden="true">↗</span></a>`;
}

function scoringExcerpt(competition) {
  if (!research.scoringText) return 'Loading the event-specific scoring entry from references/scoring-methodologies.md.';
  const lines = research.scoringText.split(/\r?\n/);
  const needles = [competition.name, ...competition.searchTerms].map((value) => value.toLowerCase());
  const match = lines.findIndex((line) => needles.some((needle) => line.toLowerCase().includes(needle)));
  if (match < 0) return 'No event-specific scoring entry was found in the local scoring-methodologies reference.';
  const columns = lines[match].split('|').map((column) => column.trim());
  const evidence = columns.length >= 4 ? columns[2] : lines.slice(match, match + 2).join(' ');
  const cleaned = evidence.replace(/^#+\s*/gm, '').replace(/\[([^\]]+)\]\([^)]+\)/g, '$1').replace(/[|*`]/g, '').replace(/\s+/g, ' ').trim();
  if (cleaned.length <= 850) return cleaned;
  const truncationPoint = cleaned.lastIndexOf(' ', 850);
  return `${cleaned.slice(0, truncationPoint > 0 ? truncationPoint : 850)}…`;
}

function saveWorkspace(showStatus = false) {
  state.project = Object.fromEntries(fieldIds.map((id) => [id, projectElements[id]?.value ?? '']));
  try {
    localStorage.setItem(WORKSPACE_KEY, JSON.stringify(state));
    if (showStatus) document.getElementById('save-status').textContent = 'Draft saved locally';
  } catch {
    document.getElementById('save-status').textContent = 'Could not save locally; browser storage may be full';
  }
}

function restoreProjectFields() {
  for (const id of fieldIds) projectElements[id].value = state.project[id] ?? '';
}

function renderCompetitionOptions() {
  const select = document.getElementById('competition-select');
  select.innerHTML = COMPETITIONS.map((item) => `<option value="${escapeHtml(item.id)}">${escapeHtml(item.name)}</option>`).join('');
  select.querySelector('option[value="custom"]').textContent = state.customDefinition.name;
  select.value = state.competitionId;
}

function renderCustomEditor() {
  const editor = document.getElementById('custom-rubric-editor');
  editor.hidden = state.competitionId !== 'custom';
  if (editor.hidden) return;
  document.getElementById('custom-event-name').value = state.customDefinition.name ?? '';
  document.getElementById('custom-challenge-name').value = state.customDefinition.challenge ?? '';
  document.getElementById('custom-weight-model').value = state.customDefinition.model === 'user-published-weights'
    ? 'user-published-weights'
    : 'internal';
  document.getElementById('custom-source-url').value = state.customDefinition.sourceUrl ?? '';
  document.getElementById('custom-criteria-lines').value = state.customDefinition.criteriaText ?? '';
}

function renderCompetitionInfo() {
  const competition = currentCompetition();
  renderCustomEditor();
  document.getElementById('competition-status').textContent = competition.status;
  document.getElementById('competition-factors').textContent = competition.factors;
  document.getElementById('official-scoring-excerpt').textContent = scoringExcerpt(competition);
  document.getElementById('research-boundary').textContent = `${(REFERENCE_CASES[competition.id] ?? '').replace(/`/g, '')} Only sourced rank/result links are treated as comparisons; event-related but unranked repositories, self-reported outcomes, provisional boards, and unknown judged versions stay labeled as such.`;
  const links = [
    safeLink(competition.sourceUrl, competition.id === 'custom'
      ? competition.model === 'user-published-weights' ? 'User-entered rubric source (not verified)' : 'User-provided context source'
      : 'Official / primary event source'),
    safeLink(competition.secondarySourceUrl, 'Additional event source'),
    safeLink(competition.leaderboardUrl, 'Recorded leaderboard'),
  ].filter(Boolean);
  document.getElementById('competition-sources').innerHTML = links.join('');
}

function renderCriteria() {
  const competition = currentCompetition();
  const ratings = currentRatings();
  const totalWeight = competition.criteria.reduce((sum, item) => sum + item.weight, 0);
  document.getElementById('weight-total').textContent = `${totalWeight}% model weight`;
  document.getElementById('criteria-list').innerHTML = competition.criteria.map((criterion) => {
    const assessment = ratings[criterion.id] ?? {};
    const options = ['<option value="">Choose 0–5</option>'];
    for (let score = 0; score <= 5; score += 1) {
      const selected = String(assessment.rating ?? '') === String(score) ? ' selected' : '';
      options.push(`<option value="${score}"${selected}>${score} / 5</option>`);
    }
    return `<article class="criterion-card">
      <div class="criterion-top"><h4>${escapeHtml(criterion.label)}</h4><span class="weight-pill">${criterion.weight}% weight</span></div>
      <p class="criterion-description">${escapeHtml(criterion.description)}</p>
      <div class="criterion-controls">
        <div><label class="field-label" for="rating-${escapeHtml(criterion.id)}">Self-rating</label><select class="control rating-input" id="rating-${escapeHtml(criterion.id)}" data-criterion-id="${escapeHtml(criterion.id)}">${options.join('')}</select></div>
        <div><label class="field-label" for="evidence-${escapeHtml(criterion.id)}">Evidence / gap note</label><textarea class="control evidence-input" id="evidence-${escapeHtml(criterion.id)}" data-criterion-id="${escapeHtml(criterion.id)}" rows="2" maxlength="1200" placeholder="Name the source, path, test, screenshot, or demo step.">${escapeHtml(assessment.evidence ?? '')}</textarea></div>
      </div>
    </article>`;
  }).join('');
}

function projectSnapshot() {
  return Object.fromEntries(fieldIds.map((id) => [id, projectElements[id].value.trim()]));
}

function renderReadiness() {
  const readiness = calculateReadiness(projectSnapshot(), currentCompetition().criteria, currentRatings());
  document.getElementById('readiness-count').textContent = `${readiness.passedCount} / ${readiness.totalCount}`;
  const bar = document.getElementById('readiness-bar');
  bar.value = readiness.percentage;
  bar.textContent = `${readiness.percentage}%`;
  bar.setAttribute('aria-valuetext', `${readiness.percentage}% checklist items complete`);
  document.getElementById('readiness-list').innerHTML = readiness.checks.map((check) =>
    `<li class="${check.passed ? 'is-passed' : ''}">${escapeHtml(check.label)}</li>`,
  ).join('');
}

function renderCriterionBars(scoreResult) {
  const root = document.getElementById('criterion-results');
  if (!scoreResult.isComplete) {
    root.innerHTML = '';
    return;
  }
  const ratings = currentRatings();
  root.innerHTML = currentCompetition().criteria.map((criterion) => {
    const value = Number(ratings[criterion.id]?.rating);
    const contribution = (value / 5) * criterion.weight;
    return `<div class="criterion-result"><span>${escapeHtml(criterion.label)}</span><progress class="mini-progress" max="100" value="${(value / 5) * 100}" aria-label="${escapeHtml(criterion.label)} rating ${value} of 5"></progress><strong>${contribution.toFixed(1)}</strong></div>`;
  }).join('');
}

function renderAssessment() {
  const competition = currentCompetition();
  if (hasPendingCustomEdits()) {
    document.getElementById('score-kind').textContent = 'Unapplied rubric edits';
    document.getElementById('score-value').textContent = '—';
    document.getElementById('score-explanation').textContent = 'Apply a valid custom rubric before reviewing its assessment; the previous score is hidden until the new weights are active.';
    document.getElementById('assessment-progress').textContent = 'The custom rubric contains unsaved edits; no score is currently associated with these draft criteria.';
    document.getElementById('criterion-results').innerHTML = '';
    document.getElementById('improvement-list').innerHTML = '<li>Apply the custom rubric and attach evidence to each criterion before evaluating.</li>';
    return;
  }
  const ratings = currentRatings();
  const scoreResult = calculateWeightedScore(competition.criteria, ratings);
  document.getElementById('score-kind').textContent = scoreResult.isComplete ? competition.modelLabel : 'Not scored';
  document.getElementById('score-value').textContent = scoreResult.isComplete ? scoreResult.score.toFixed(1) : '—';
  document.getElementById('score-explanation').textContent = scoreResult.isComplete
    ? competition.model === 'published-weights'
      ? 'This is your weighted self-assessment using the published detailed-rules weights. It is not a judge result; the event overview presents a conflicting criteria summary.'
      : competition.model === 'user-published-weights'
        ? 'This is a self-assessment using criteria and weights you entered. The app has not independently verified the linked source or whether it is the operative rubric; this is not an organizer score.'
        : 'This is an internal estimate based on your own evidence ratings and the displayed planning weights. It is not an organizer score or prediction.'
    : 'Add a rating and traceable evidence note for every criterion before a numeric assessment is shown.';
  document.getElementById('assessment-progress').textContent = scoreResult.isComplete
    ? 'Every criterion has a rating and evidence note. Verify that each note points to a real artifact/test before treating the checklist as submission-ready.'
    : `${scoreResult.missingRatingIds.length} rating${scoreResult.missingRatingIds.length === 1 ? '' : 's'} and ${scoreResult.missingEvidenceIds.length} evidence note${scoreResult.missingEvidenceIds.length === 1 ? '' : 's'} still needed; no number is shown until both are complete.`;
  renderCriterionBars(scoreResult);

  const actions = buildImprovementActions(competition.criteria, ratings);
  if (competition.model !== 'published-weights') {
    actions.unshift('Confirm the exact event rubric, score formula, submission rules, and judging stages from an official source before relying on any numeric estimate.');
  }
  const improvementList = document.getElementById('improvement-list');
  improvementList.innerHTML = actions.length
    ? actions.slice(0, 7).map((action) => `<li>${escapeHtml(action)}</li>`).join('')
    : '<li>No criterion gap found in this self-review; verify claims against artifacts and test the deployed workflow.</li>';
}

function eventText(record) {
  return [record.event_edition, record.event_name, record.challenge, record.edition_or_challenge].filter(Boolean).join(' ').toLowerCase();
}

function relatedToCompetition(record, competition) {
  const text = eventText(record);
  return competition.searchTerms.some((term) => text.includes(term.toLowerCase()));
}

function distinctLeaderboardRows(rows) {
  const byParticipant = new Map();
  for (const row of rows) {
    const name = row.participant_name_exact?.trim();
    if (!name) continue;
    const previous = byParticipant.get(name);
    const numericScore = Number.isFinite(Number(row.score)) && row.score?.trim() !== '';
    const previousHasScore = previous && Number.isFinite(Number(previous.score)) && previous.score?.trim() !== '';
    const challengeIsSpecific = !/exact challenge not established|challenge unknown/i.test(row.edition_or_challenge ?? '');
    const previousIsSpecific = previous && !/exact challenge not established|challenge unknown/i.test(previous.edition_or_challenge ?? '');
    if (!previous || (numericScore && !previousHasScore) || (challengeIsSpecific && !previousIsSpecific)) {
      byParticipant.set(name, row);
    }
  }
  return [...byParticipant.values()].sort((left, right) => {
    const leftRank = Number.parseInt(left.rank_displayed, 10) || Number.MAX_SAFE_INTEGER;
    const rightRank = Number.parseInt(right.rank_displayed, 10) || Number.MAX_SAFE_INTEGER;
    return leftRank - rightRank;
  });
}

function findParticipantRecord(name, records) {
  const normalized = name.toLowerCase();
  return records.find((record) => (record.participant_or_team ?? '').toLowerCase().includes(normalized));
}

function renderLeaderboardEvidence(competition) {
  const root = document.getElementById('leaderboard-evidence');
  const records = distinctLeaderboardRows(research.leaderboard.filter((row) => relatedToCompetition(row, competition)));
  if (records.length === 0) {
    root.innerHTML = '<p class="empty-state">No numeric leaderboard capture for this exact competition is stored in the local database. Do not treat podiums or author-reported outcomes as a complete leaderboard.</p>';
    return;
  }

  const visible = records.slice(0, 10);
  root.innerHTML = visible.map((row) => {
    const rawRank = row.rank_displayed?.trim() || 'Rank not published';
    const rankLabel = /^\d+$/.test(rawRank) ? `#${rawRank}` : rawRank;
    const score = row.score?.trim() ? escapeHtml(row.score) : 'not recorded';
    const label = escapeHtml(row.score_label || 'score type unknown');
    const status = escapeHtml(row.leaderboard_status || row.event_status || 'status unknown');
    const name = escapeHtml(row.participant_name_exact);
    const url = safeLink(row.evidence_source || row.event_url, 'Open source record');
    return `<article class="evidence-card"><h4>${escapeHtml(rankLabel)} · ${name}</h4><p class="evidence-meta">Displayed ${score} · ${label}</p><p>${status}</p>${url}</article>`;
  }).join('');
}

function resultDescription(competition, repository, participantRecord) {
  if (participantRecord?.rank_or_result) {
    return `${participantRecord.rank_or_result}. ${participantRecord.result_evidence_type || 'Result evidence type not specified.'}`;
  }
  const notes = repository.relevant_source_paths_and_notes || repository.inspected_scope || repository.notes || '';
  return notes || `${competition.name}: no matching participant result note in the structured participant database.`;
}

function renderHistoricalProjects(competition) {
  const root = document.getElementById('historical-projects');
  const candidateNames = competition.resultNames.map((name) => name.toLowerCase());
  const records = research.repositories.filter((record) => {
    if (!relatedToCompetition(record, competition)) return false;
    const participant = (record.participant_name_displayed ?? '').toLowerCase();
    return candidateNames.some((name) => participant.includes(name));
  });

  if (records.length === 0) {
    const message = competition.id === 'tcu'
      ? 'No top-ten name currently has a defensible public GitHub/repository match in the existing database.'
      : 'No result-linked source repository is recorded for this event in the local repository database.';
    root.innerHTML = `<p class="empty-state">${escapeHtml(message)} Other event-related but unranked candidates are intentionally excluded from scored comparisons.</p>`;
    return;
  }

  root.innerHTML = records.map((repository) => {
    const participantName = repository.participant_name_displayed || repository.github_owner || 'Unspecified participant';
    const participantRecord = findParticipantRecord(participantName, research.participants);
    const identity = repository.participant_identity_confidence || participantRecord?.participant_identity_confidence || 'Unknown';
    const repositoryOwner = repository.repository_ownership_confidence || 'Unknown';
    const eventMatch = repository.competition_connection_confidence || 'Unknown';
    const version = repository.exact_submission_version_confidence || 'Unknown';
    const inspection = repository.inspection_status || 'Inspection status not recorded';
    const sha = repository.observed_commit || '';
    const baseUrl = safeWebUrl(repository.repository_url);
    const commitUrl = baseUrl && sha ? `${baseUrl.replace(/\/$/, '')}/tree/${encodeURIComponent(sha)}` : baseUrl;
    const summary = resultDescription(competition, repository, participantRecord).replace(/\s+/g, ' ').slice(0, 240);
    const repositoryNote = repository.relevant_files || '';
    const link = safeLink(commitUrl, sha ? `Inspect pinned source · ${sha.slice(0, 10)}` : 'Open public repository');
    return `<article class="evidence-card">
      <h4>${escapeHtml(repository.repository_name || 'Repository')} · ${escapeHtml(participantName)}</h4>
      <p class="evidence-meta">Participant identity: ${escapeHtml(identity)} · Repository ownership: ${escapeHtml(repositoryOwner)} · Event connection: ${escapeHtml(eventMatch)} · Exact judged version: ${escapeHtml(version)}</p>
      <p>${escapeHtml(summary)}</p>
      <p>Research inspection: ${escapeHtml(inspection)}</p>
      ${repositoryNote ? `<p>Repository record note: ${escapeHtml(String(repositoryNote).slice(0, 300))}</p>` : ''}
      ${link}
      <a href="../references/repository-reverse-engineering.md" target="_blank" rel="noopener noreferrer">Open source-path analysis <span aria-hidden="true">↗</span></a>
    </article>`;
  }).join('');
}

function renderResearch() {
  if (!research.loaded) return;
  const competition = currentCompetition();
  renderLeaderboardEvidence(competition);
  renderHistoricalProjects(competition);
  const relevantLeaderboard = distinctLeaderboardRows(research.leaderboard.filter((row) => relatedToCompetition(row, competition)));
  const relevantRepos = research.repositories.filter((row) => relatedToCompetition(row, competition));
  const counts = `Research files loaded: ${research.leaderboard.length} leaderboard observations, ${research.participants.length} participant records, ${research.repositories.length} repository records. ${relevantLeaderboard.length} unique leaderboard names and ${relevantRepos.length} event-associated repository records appear for this selection; only defensible result-linked repos are compared above.`;
  document.getElementById('database-summary').textContent = counts;
  document.getElementById('research-status').textContent = research.failures.length
    ? `Some research files unavailable (${research.failures.join(', ')})`
    : `Connected to local evidence files · ${relevantLeaderboard.length} unique result names`;
}

async function loadResearch() {
  const files = [
    ['leaderboard', '../references/leaderboard-database.csv', 'csv'],
    ['participants', '../references/participant-database.csv', 'csv'],
    ['repositories', '../references/repository-database.csv', 'csv'],
    ['scoringText', '../references/scoring-methodologies.md', 'text'],
    ['caseStudiesText', '../references/research-case-studies.md', 'text'],
  ];
  const results = await Promise.all(files.map(async ([key, url, format]) => {
    try {
      const response = await fetch(url, { cache: 'no-store' });
      if (!response.ok) throw new Error(String(response.status));
      const body = await response.text();
      return { key, value: format === 'csv' ? parseCsv(body) : body };
    } catch (error) {
      return { key, error: `${key}:${error.message}` };
    }
  }));

  for (const result of results) {
    if (result.error) research.failures.push(result.error);
    else research[result.key] = result.value;
  }
  research.loaded = true;
  renderCompetitionInfo();
  renderResearch();
}

function renderHistory() {
  const list = document.getElementById('history-list');
  const chart = document.getElementById('history-chart');
  const exportButton = document.getElementById('export-button');
  if (hasPendingCustomEdits()) {
    exportButton.disabled = true;
    chart.innerHTML = '<span class="empty-state">History is hidden until the custom rubric edits are applied.</span>';
    list.innerHTML = '<li class="empty-state">These draft criteria have no matching saved review series.</li>';
    return;
  }
  const competition = currentCompetition();
  const signature = rubricSignature(competition);
  const competitionHistory = history.filter((item) => item.competitionId === competition.id && item.rubricSignature === signature);
  exportButton.disabled = competitionHistory.length === 0;
  if (competitionHistory.length === 0) {
    chart.innerHTML = '<span class="empty-state">Evaluate a complete rubric to start tracking this competition.</span>';
    list.innerHTML = '<li class="empty-state">No saved reviews for this competition yet.</li>';
    return;
  }

  const recent = competitionHistory.slice(0, 6).reverse();
  chart.innerHTML = recent.map((item, index) => {
    const label = `${item.projectName || 'Project'} · ${item.competitionName} · ${item.score} of 100`;
    const value = Math.max(0, Math.min(100, Number(item.score) || 0));
    return `<div class="history-bar" title="${escapeHtml(label)}"><small>${index + 1}</small><progress class="history-progress" max="100" value="${value}" aria-label="${escapeHtml(label)}"></progress><strong>${value.toFixed(1)}</strong></div>`;
  }).join('');
  list.innerHTML = competitionHistory.slice(0, 10).map((item) => {
    const date = new Date(item.createdAt);
    const dateLabel = Number.isNaN(date.getTime()) ? 'Unknown date' : date.toLocaleString();
    return `<li class="history-item"><strong>${escapeHtml(item.projectName || 'Untitled project')} · ${escapeHtml(item.competitionName)}</strong><span class="history-score">${Number(item.score).toFixed(1)}</span><small>${escapeHtml(item.scoreLabel)} · ${escapeHtml(dateLabel)}</small></li>`;
  }).join('');
}

function persistHistory() {
  try {
    localStorage.setItem(HISTORY_KEY, JSON.stringify(history));
  } catch {
    document.getElementById('save-status').textContent = 'Review calculated, but score history could not be stored';
  }
}

function runAssessment() {
  if (hasPendingCustomEdits()) {
    document.getElementById('save-status').textContent = 'Apply valid custom rubric edits before evaluating';
    document.getElementById('apply-custom-rubric').focus();
    return;
  }
  const competition = currentCompetition();
  const ratings = currentRatings();
  const project = projectSnapshot();
  const score = calculateWeightedScore(competition.criteria, ratings);
  renderAssessment();
  renderReadiness();

  if (!score.isComplete) {
    document.getElementById('save-status').textContent = 'Complete every criterion rating before saving a score-history entry';
    const firstMissingId = score.missingRatingIds[0] ?? score.missingEvidenceIds[0];
    const inputType = score.missingRatingIds.length > 0 ? 'rating' : 'evidence';
    const firstMissing = document.getElementById(`${inputType}-${firstMissingId}`);
    firstMissing?.focus();
    return;
  }

  const record = {
    id: `${Date.now()}-${Math.random().toString(16).slice(2, 8)}`,
    createdAt: new Date().toISOString(),
    competitionId: competition.id,
    competitionName: competition.name,
    rubricSignature: rubricSignature(competition),
    projectName: project.projectName || 'Untitled project',
    model: competition.model,
    scoreLabel: competition.modelLabel,
    score: score.score,
    criteria: competition.criteria.map((criterion) => ({
      id: criterion.id,
      label: criterion.label,
      weight: criterion.weight,
      rating: Number(ratings[criterion.id].rating),
      evidence: ratings[criterion.id].evidence ?? '',
    })),
    project,
  };
  history = [record, ...history].slice(0, MAX_HISTORY);
  persistHistory();
  renderHistory();
  document.getElementById('save-status').textContent = 'Review evaluated and saved locally';
}

function downloadJson(value, filename) {
  const blob = new Blob([JSON.stringify(value, null, 2)], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement('a');
  anchor.href = url;
  anchor.download = filename;
  document.body.append(anchor);
  anchor.click();
  anchor.remove();
  URL.revokeObjectURL(url);
}

function loadResiliaExample() {
  state.competitionId = 'tcu';
  document.getElementById('competition-select').value = state.competitionId;
  state.project = {
    projectName: 'RESILIA — reference source review',
    problemStatement: 'The Last-Mile Healthcare Crisis: Preventing Essential Medicine Stockouts Before They Happen (official event title; exact original prompt text not preserved in the inspected repository).',
    summary: 'A synthetic-data browser simulator for multi-facility shortage triage. It forecasts demand, ranks timely physical stock checks by decision swing, protects donor reserves, allocates eligible lots, plans procurement, and compares three policies. This is a reference example, not the user’s submitted project.',
    repositoryUrl: 'https://github.com/mohamed-kaif-1/Resilia',
    deploymentUrl: 'https://resilia-health.vercel.app/',
    documentationUrl: 'https://github.com/mohamed-kaif-1/Resilia/blob/50e496af8f2f3ebe589f71632c8adaee55c023ec/README.md',
    screenshotUrls: '',
    architecture: 'Commit 50e496af8f2f3ebe589f71632c8adaee55c023ec: React 19 + TypeScript + Vite; fixture-driven browser application; pure domain modules; React Context state; no backend API, database, authentication, or external service identified in reviewed source.',
    aiApproach: 'No LLM, prompt, agent, or external AI service found. Demand forecasting uses trailing-average and seasonal-naive baselines; inventory and allocation decisions are deterministic. README says the data is synthetic.',
    testEvidence: 'Inspected test definitions: tests/unit/forecast.test.ts, tests/unit/verification.test.ts, tests/unit/invariants.test.ts, tests/e2e/dashboard.spec.ts, and tests/e2e/a11y-perf.spec.ts. The research did not execute these competitor tests. docs/EVIDENCE.md contains author-reported outcomes.',
    securityEvidence: 'src/domain/validation.ts defines bounds and invariants; vercel.json declares CSP/security headers. docs/EVIDENCE.md says the hardening branch was not deployed and live headers differed. Prototype uses synthetic data and has no live clinical/warehouse/purchasing integrations. No production security certification is implied.',
  };
  state.ratingsByCompetition.tcu = {
    'problem-fit': { rating: '', evidence: 'The README describes stockout triage, uncertainty, dispatch timing, and reserve protection. The exact judged submission is unknown.' },
    functionality: { rating: '', evidence: 'Seven pages and the before/after verification flow are present in source; E2E definitions exist but were not run in this research.' },
    innovation: { rating: '', evidence: 'Decision-swing-ranked stock verification is a source-level design observation; it is not evidence that the feature caused a rank.' },
    engineering: { rating: '', evidence: 'Input bounds, domain tests, UI tests, and configured headers are visible. Test/deployment results remain author-reported or unverified.' },
    'ai-appropriateness': { rating: '', evidence: 'No LLM or external AI service is present in the pinned snapshot; deterministic forecasting and allocation are observable. The exact judged implementation is unknown.' },
    experience: { rating: '', evidence: 'Task-oriented pages, status explanations, and responsive/a11y test definitions are present; no fresh full accessibility audit was performed.' },
  };
  persistWorkspaceState();
  restoreProjectFields();
  renderCriteria();
  renderCompetitionInfo();
  renderAssessment();
  renderReadiness();
  renderResearch();
  document.getElementById('save-status').textContent = 'Loaded a source-pinned reference example; no ratings or competition score were imported';
}

function persistWorkspaceState() {
  try {
    localStorage.setItem(WORKSPACE_KEY, JSON.stringify(state));
  } catch {
    document.getElementById('save-status').textContent = 'Could not save locally; browser storage may be full';
  }
}

function applyCustomRubric() {
  const status = document.getElementById('custom-rubric-status');
  const sourceUrl = document.getElementById('custom-source-url').value.trim();
  const model = document.getElementById('custom-weight-model').value;
  try {
    const criteriaText = document.getElementById('custom-criteria-lines').value;
    const criteria = parseRubricLines(criteriaText);
    if (model === 'user-published-weights' && !safeWebUrl(sourceUrl)) {
      throw new TypeError('Add an official HTTP(S) rubric source before applying published weights.');
    }

    const eventName = document.getElementById('custom-event-name').value.trim() || 'Custom competition';
    const challenge = document.getElementById('custom-challenge-name').value.trim() || 'Custom challenge';
    state.customDefinition = {
      ...defaultCustom,
      ...state.customDefinition,
      id: 'custom',
      name: eventName,
      challenge,
      model,
      modelLabel: model === 'user-published-weights'
        ? 'User-entered published weights — self-assessment, not official score'
        : 'Internal estimate — not an official score',
      status: model === 'user-published-weights'
        ? 'You entered this rubric and its source link; the app does not independently verify the source contents or judging method.'
        : 'This is a user-defined internal rubric. No official scoring claims are made.',
      factors: `${criteria.length} user-entered criteria; weights total 100. ${model === 'user-published-weights' ? 'Weights were marked as published by the user, not independently verified.' : 'Weights are internal planning estimates.'}`,
      sourceUrl: safeWebUrl(sourceUrl) ?? '',
      searchTerms: [],
      resultNames: [],
      criteria,
      criteriaText,
    };
    state.competitionId = 'custom';
    state.ratingsByCompetition.custom = {};
    persistWorkspaceState();
    renderCompetitionOptions();
    renderCompetitionInfo();
    renderCriteria();
    renderAssessment();
    renderReadiness();
    renderResearch();
    renderHistory();
    status.textContent = `Applied ${criteria.length} criteria with a 100% total; prior custom ratings were cleared.`;
  } catch (error) {
    status.textContent = error.message || 'Could not apply this rubric.';
  }
}

function clearWorkspace() {
  state.competitionId = 'tcu';
  state.project = {};
  state.ratingsByCompetition = {};
  state.customDefinition = {
    ...defaultCustom,
    criteria: [...defaultCustom.criteria],
    criteriaText: DEFAULT_CUSTOM_CRITERIA_TEXT,
  };
  persistWorkspaceState();
  renderCompetitionOptions();
  restoreProjectFields();
  renderCriteria();
  renderCompetitionInfo();
  renderAssessment();
  renderReadiness();
  renderResearch();
  document.getElementById('save-status').textContent = 'Workspace cleared; saved review history is preserved';
}

document.getElementById('assessment-form').addEventListener('submit', (event) => {
  event.preventDefault();
  saveWorkspace();
  runAssessment();
});

document.getElementById('competition-select').addEventListener('change', (event) => {
  state.competitionId = event.target.value;
  persistWorkspaceState();
  renderCompetitionInfo();
  renderCriteria();
  renderAssessment();
  renderReadiness();
  renderResearch();
  renderHistory();
});

document.getElementById('assessment-form').addEventListener('input', (event) => {
  const target = event.target;
  if (target.matches('.project-field')) {
    state.project[target.name] = target.value;
    saveWorkspace();
  } else if (target.matches('.rating-input, .evidence-input')) {
    const id = target.dataset.criterionId;
    const current = currentRatings();
    current[id] = { ...(current[id] ?? {}), [target.matches('.rating-input') ? 'rating' : 'evidence']: target.value };
    state.ratingsByCompetition[state.competitionId] = current;
    persistWorkspaceState();
  } else {
    return;
  }
  renderAssessment();
  renderReadiness();
});

document.getElementById('assessment-form').addEventListener('change', (event) => {
  const target = event.target;
  if (!target.matches('.rating-input, .evidence-input')) return;
  const id = target.dataset.criterionId;
  const current = currentRatings();
  current[id] = { ...(current[id] ?? {}), [target.matches('.rating-input') ? 'rating' : 'evidence']: target.value };
  state.ratingsByCompetition[state.competitionId] = current;
  persistWorkspaceState();
  renderAssessment();
  renderReadiness();
});

const customEditor = document.getElementById('custom-rubric-editor');
function markCustomRubricDirty() {
  if (!hasPendingCustomEdits()) return;
  document.getElementById('custom-rubric-status').textContent = 'Draft edits are not applied; the previous score is hidden until these criteria pass validation.';
  renderAssessment();
  renderHistory();
}
customEditor.addEventListener('input', markCustomRubricDirty);
customEditor.addEventListener('change', markCustomRubricDirty);

document.getElementById('load-example').addEventListener('click', loadResiliaExample);
document.getElementById('apply-custom-rubric').addEventListener('click', applyCustomRubric);
document.getElementById('clear-workspace').addEventListener('click', clearWorkspace);
document.getElementById('clear-history').addEventListener('click', () => {
  const competition = currentCompetition();
  if (!history.some((item) => item.competitionId === competition.id)
    || !window.confirm(`Clear saved score progression for ${competition.name}?`)) return;
  history = history.filter((item) => item.competitionId !== competition.id);
  persistHistory();
  renderHistory();
  document.getElementById('save-status').textContent = `Score history cleared for ${competition.name}`;
});
document.getElementById('export-button').addEventListener('click', () => {
  const competition = currentCompetition();
  const signature = rubricSignature(competition);
  const record = history.find((item) => item.competitionId === competition.id && item.rubricSignature === signature);
  if (!record) return;
  downloadJson(record, `competition-assessment-${record.competitionId}.json`);
});

renderCompetitionOptions();
restoreProjectFields();
renderCompetitionInfo();
renderCriteria();
renderAssessment();
renderReadiness();
renderHistory();
loadResearch();