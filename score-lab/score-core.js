export function parseCsv(input) {
  const text = String(input ?? '').replace(/^\uFEFF/, '');
  const rows = [];
  let row = [];
  let field = '';
  let quoted = false;

  for (let index = 0; index < text.length; index += 1) {
    const character = text[index];
    const next = text[index + 1];

    if (quoted) {
      if (character === '"' && next === '"') {
        field += '"';
        index += 1;
      } else if (character === '"') {
        quoted = false;
      } else {
        field += character;
      }
      continue;
    }

    if (character === '"' && field.length === 0) {
      quoted = true;
    } else if (character === ',') {
      row.push(field);
      field = '';
    } else if (character === '\n') {
      row.push(field.replace(/\r$/, ''));
      if (row.some((cell) => cell.trim() !== '')) rows.push(row);
      row = [];
      field = '';
    } else {
      field += character;
    }
  }

  if (field.length > 0 || row.length > 0) {
    row.push(field.replace(/\r$/, ''));
    if (row.some((cell) => cell.trim() !== '')) rows.push(row);
  }

  if (rows.length === 0) return [];
  const headers = rows[0].map((header) => header.trim());
  return rows.slice(1).map((cells) =>
    Object.fromEntries(headers.map((header, index) => [header, cells[index] ?? ''])),
  );
}

export function parseRubricLines(input) {
  const lines = String(input ?? '').split(/\r?\n/).map((line) => line.trim()).filter(Boolean);
  if (lines.length === 0) throw new TypeError('Add at least one criterion line.');
  if (lines.length > 20) throw new RangeError('A custom rubric can contain at most 20 criteria.');

  const ids = new Set();
  const criteria = lines.map((line, index) => {
    if (line.length > 1200) throw new RangeError(`Line ${index + 1} is too long.`);
    const [rawLabel, rawWeight, ...descriptionParts] = line.split('|').map((part) => part.trim());
    if (!rawLabel || !rawWeight) {
      throw new TypeError(`Line ${index + 1} must use: Criterion label | weight | description.`);
    }
    const weight = Number(rawWeight);
    if (!Number.isFinite(weight) || weight <= 0) {
      throw new RangeError(`Line ${index + 1} must have a positive numeric weight.`);
    }
    const slug = rawLabel.slice(0, 100).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || `criterion-${index + 1}`;
    let id = slug;
    let suffix = 2;
    while (ids.has(id)) {
      id = `${slug}-${suffix}`;
      suffix += 1;
    }
    ids.add(id);
    return {
      id,
      label: rawLabel.slice(0, 100),
      weight,
      description: (descriptionParts.join(' | ') || rawLabel).slice(0, 300),
    };
  });

  const totalWeight = criteria.reduce((sum, criterion) => sum + criterion.weight, 0);
  if (Math.abs(totalWeight - 100) > 0.001) {
    throw new RangeError(`Custom criterion weights must total 100; received ${totalWeight}.`);
  }
  return criteria;
}

function ratingValue(value) {
  const rating = typeof value === 'object' && value !== null ? value.rating : value;
  if (rating === '' || rating === null || rating === undefined) return null;
  const parsed = Number(rating);
  return Number.isInteger(parsed) && parsed >= 0 && parsed <= 5 ? parsed : null;
}

export function calculateWeightedScore(criteria, ratings) {
  if (!Array.isArray(criteria) || criteria.length === 0) {
    throw new TypeError('At least one criterion is required.');
  }

  const ids = new Set();
  let totalWeight = 0;
  for (const criterion of criteria) {
    if (!criterion || typeof criterion.id !== 'string' || criterion.id.length === 0) {
      throw new TypeError('Every criterion must have a non-empty id.');
    }
    if (ids.has(criterion.id)) throw new TypeError(`Duplicate criterion id: ${criterion.id}`);
    ids.add(criterion.id);
    if (!Number.isFinite(criterion.weight) || criterion.weight <= 0) {
      throw new RangeError(`Criterion ${criterion.id} must have a positive numeric weight.`);
    }
    totalWeight += criterion.weight;
  }

  if (Math.abs(totalWeight - 100) > 0.001) {
    throw new RangeError(`Criterion weights must total 100; received ${totalWeight}.`);
  }

  const missingRatingIds = criteria
    .filter((criterion) => ratingValue(ratings?.[criterion.id]) === null)
    .map((criterion) => criterion.id);
  const missingEvidenceIds = criteria
    .filter((criterion) => !hasValue(ratings?.[criterion.id]?.evidence))
    .map((criterion) => criterion.id);
  const missingIds = criteria
    .filter((criterion) => missingRatingIds.includes(criterion.id) || missingEvidenceIds.includes(criterion.id))
    .map((criterion) => criterion.id);
  if (missingIds.length > 0) {
    return {
      score: null,
      isComplete: false,
      ratedCount: criteria.length - missingRatingIds.length,
      evidenceCount: criteria.length - missingEvidenceIds.length,
      totalCount: criteria.length,
      totalWeight,
      missingIds,
      missingRatingIds,
      missingEvidenceIds,
    };
  }

  const score = criteria.reduce(
    (total, criterion) => total + ((ratingValue(ratings[criterion.id]) ?? 0) / 5) * criterion.weight,
    0,
  );

  return {
    score: Math.round((score + Number.EPSILON) * 10) / 10,
    isComplete: true,
    ratedCount: criteria.length,
    evidenceCount: criteria.length,
    totalCount: criteria.length,
    totalWeight,
    missingIds: [],
    missingRatingIds: [],
    missingEvidenceIds: [],
  };
}

function hasValue(value) {
  return typeof value === 'string' && value.trim().length > 0;
}

function looksLikeWebUrl(value) {
  if (!hasValue(value)) return false;
  try {
    const url = new URL(value.trim());
    return url.protocol === 'https:' || url.protocol === 'http:';
  } catch {
    return false;
  }
}

function hasWebLinks(value) {
  if (!hasValue(value)) return false;
  const links = value.split(/\r?\n/).map((link) => link.trim()).filter(Boolean);
  return links.length > 0 && links.every(looksLikeWebUrl);
}

export function calculateReadiness(project, criteria, ratings) {
  const evidenceComplete = criteria.every((criterion) => {
    const rating = ratingValue(ratings?.[criterion.id]);
    const evidence = ratings?.[criterion.id]?.evidence;
    return rating !== null && hasValue(evidence);
  });

  const checks = [
    {
      id: 'brief',
      label: 'Problem statement and solution summary',
      passed: hasValue(project.problemStatement) && hasValue(project.summary),
      required: true,
    },
    {
      id: 'repository',
      label: 'Public source repository link',
      passed: looksLikeWebUrl(project.repositoryUrl),
      required: true,
    },
    {
      id: 'deployment',
      label: 'Runnable demo or deployment link',
      passed: looksLikeWebUrl(project.deploymentUrl),
      required: true,
    },
    {
      id: 'documentation',
      label: 'Documentation link',
      passed: looksLikeWebUrl(project.documentationUrl),
      required: true,
    },
    {
      id: 'screenshots',
      label: 'Screenshot or demo-artifact link',
      passed: hasWebLinks(project.screenshotUrls),
      required: true,
    },
    {
      id: 'engineering',
      label: 'Testing, reliability, and security evidence recorded',
      passed: hasValue(project.testEvidence) && hasValue(project.securityEvidence),
      required: true,
    },
    {
      id: 'ai',
      label: 'AI approach or explicit “not used” decision documented',
      passed: hasValue(project.aiApproach),
      required: true,
    },
    {
      id: 'criteria',
      label: 'Every criterion rated with evidence notes',
      passed: evidenceComplete,
      required: true,
    },
  ];

  const passedCount = checks.filter((check) => check.passed).length;
  return {
    checks,
    passedCount,
    totalCount: checks.length,
    percentage: Math.round((passedCount / checks.length) * 100),
    isReady: passedCount === checks.length,
  };
}

export function buildImprovementActions(criteria, ratings) {
  const actions = [];
  for (const criterion of criteria) {
    const assessment = ratings?.[criterion.id] ?? {};
    const rating = ratingValue(assessment);
    if (rating === null) {
      actions.push(`Rate “${criterion.label}” and attach a concrete artifact or test as evidence.`);
    } else if (rating < 3) {
      actions.push(`Strengthen “${criterion.label}”: address the stated gap, then add a demonstrable acceptance check.`);
    }
    if (rating !== null && !hasValue(assessment.evidence)) {
      actions.push(`Add traceable evidence for “${criterion.label}” (source path, test, screenshot, or demo step).`);
    }
  }
  return [...new Set(actions)];
}