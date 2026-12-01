import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { lstatSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { dirname, extname, relative, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const output = dirname(fileURLToPath(import.meta.url));
const root = resolve(output, '../..');
const roots = ['docs', '.fugue', 'examples', 'reference'];
const ignored = new Set(['.git', '__pycache__', '.pytest_cache', 'node_modules', '.DS_Store']);
const textExtensions = new Set(['.md', '.rst', '.txt', '.adoc', '.mmd', '.chord', '.yaml', '.yml', '.json', '.toml', '.py', '.html']);
const hash = bytes => createHash('sha256').update(bytes).digest('hex');
const git = (...args) => execFileSync('git', ['-C', root, ...args], { encoding: 'utf8' }).trim();
const tracked = new Set(execFileSync('git', ['-C', root, 'ls-files', '-z', '--', ...roots], {
  encoding: 'utf8', maxBuffer: 8 * 1024 * 1024
}).split('\0'));
const files = [];
const emptyDirectories = [];
const exclusions = [];

function recordClass(path) {
  if (path.startsWith('.fugue/state/')) return 'working-state-path';
  if (path.startsWith('.fugue/future/') || path.startsWith('.fugue/work/')) return 'future-or-candidate-path';
  if (path.startsWith('.fugue/history/')) return 'historical-programme-record-path';
  if (path.startsWith('docs/adr/')) return 'architecture-record-path';
  if (path.startsWith('docs/audit/') || path.startsWith('docs/audits/')) return 'review-path';
  if (path.startsWith('docs/design/') || path.startsWith('docs/architecture/')) return 'design-path';
  if (path.startsWith('docs/spec/')) return 'specification-path';
  if (path.startsWith('examples/')) return 'example-path';
  if (path.startsWith('reference/')) return 'engineering-reference-path';
  return 'documentation-or-supporting-material-path';
}

function walk(directory) {
  const entries = readdirSync(resolve(root, directory)).sort();
  if (!entries.length) emptyDirectories.push(directory);
  for (const name of entries) {
    const path = `${directory}/${name}`;
    if (ignored.has(name)) {
      exclusions.push({ path, reason: 'cache-or-tooling-entry' });
      continue;
    }
    const absolute = resolve(root, path);
    const stat = lstatSync(absolute);
    if (stat.isSymbolicLink()) {
      exclusions.push({ path, reason: 'symlink-not-followed' });
    } else if (stat.isDirectory()) {
      walk(path);
    } else if (stat.isFile()) {
      const bytes = readFileSync(absolute);
      const text = textExtensions.has(extname(path).toLowerCase()) && !bytes.includes(0)
        ? bytes.toString('utf8') : null;
      const lines = text === null ? [] : text.split(/\r?\n/);
      const heading = lines.findIndex(line => /^#{1,6}\s+\S/.test(line));
      const status = lines.findIndex(line => /^\s*(?:\*\*)?Status(?:\*\*)?\s*:/i.test(line));
      files.push({
        path, bytes: stat.size, sha256: hash(bytes), tracked: tracked.has(path),
        corpus: path.startsWith('.fugue/history/ECOS-ecosystem-expansion/ECOS-F/') ? 'ECOS-F' : 'Chorais-parent',
        path_class_hint: recordClass(path),
        title: heading < 0 ? null : lines[heading].replace(/^#{1,6}\s+/, ''),
        title_line: heading < 0 ? null : heading + 1,
        status_line: status < 0 ? null : status + 1,
        status_text: status < 0 ? null : lines[status].trim(),
        semantic_review: 'NotReviewed',
        publication_eligibility: 'Unknown'
      });
    } else {
      exclusions.push({ path, reason: 'not-a-regular-file' });
    }
  }
}

for (const directory of roots) walk(directory);
files.sort((a, b) => a.path < b.path ? -1 : a.path > b.path ? 1 : 0);

const selections = [
  ['E01', 'chorais', 'docs/start-here.md', 1, 84],
  ['E02', 'chorais', 'docs/glossary.md', 1, 40],
  ['E03', 'chorais', 'docs/runtime/overview.md', 1, 38],
  ['E04', 'chorais', 'docs/chord/language_overview.md', 1, 78],
  ['E05', 'chorais', 'docs/scena/overview.md', 1, 29],
  ['E06', 'chorais', 'docs/providers/provider_binding_v1.md', 1, 42],
  ['E07', 'chorais', 'docs/cognition-engine-architecture.md', 1, 30],
  ['E08', 'chorais', 'docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md', 1, 105],
  ['E09', 'chorais', 'docs/adr/ADR-0107-memory-layer-separation.md', 1, 128],
  ['E10', 'chorais', 'docs/adr/ADR-0151-registry-identity-model.md', 1, 105],
  ['E11', 'chorais', 'docs/adr/ADR-0155-federation-architecture-model.md', 1, 98],
  ['E12', 'chorais', 'docs/governance/overview.md', 1, 24],
  ['E13', 'chorais', 'docs/examples/basic_scena.md', 1, 70],
  ['E14', 'chorais', 'docs/examples/replay_inspection.md', 1, 40],
  ['E15', 'chorais', 'docs/installation-and-guides/QUICKSTART.md', 1, 110],
  ['E16', 'chorais', 'docs/for-developers.md', 1, 140],
  ['E17', 'chorais', 'docs/adr/README.md', 1, 135],
  ['E18', 'chorais', 'docs/site-automation/README.md', 1, 58],
  ['E19', 'chorais', 'docs/adr/0070-docs-site-automation.md', 1, 78],
  ['E20', 'chorais', 'docs/audit/documentation-reality-and-audience-readiness-review-2026/DOCUMENTATION-REALITY-CATALOGUE.md', 1, 126],
  ['E21', 'chorais', 'docs/audit/documentation-reality-and-audience-readiness-review-2026/AUDIENCE-READINESS-INTERPRETATION-MEMORANDUM.md', 1, 100],
  ['E22', 'chorais', 'docs/audit/adoption-and-discoverability-review-2026/REPOSITORY-ARCHAEOLOGY.md', 1, 105],
  ['E23', 'chorais', '.fugue/FUGUE_ARCHITECTURE_V1.md', 1, 155],
  ['E24', 'chorais', '.fugue/repository-map.md', 1, 120],
  ['E25', 'chorais', '.fugue/HISTORY_MIGRATION_REPORT.md', 1, 65],
  ['E26', 'chorais', '.fugue/programmes/INDEX.md', 1, 55],
  ['E27', 'chorais', '.fugue/history/REGISTRY-ARCHITECTURE/RA-CORE-1/registry-core-v1.md', 1, 145],
  ['E28', 'chorais', '.fugue/history/REGISTRY-ARCHITECTURE/RA-CORE-1/ratification-record.md', 1, 95],
  ['E29', 'chorais', 'docs/design/cognition/m4-final-acceptance-assessment.md', 1, 105],
  ['E30', 'chorais', 'examples/demo/README.md', 1, 45],
  ['E31', 'chorais', 'examples/inheritance/README.md', 1, 80],
  ['E32', 'chorais', 'reference/README.md', 1, 70],
  ['E33', 'chorais', '.fugue/history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/PSU-008-understanding-lifecycle-divergence-maturity.md', 1, 125],
  ['E34', 'chorais', '.fugue/codebase-guide.md', 1, 145],
  ['E35', 'chorais', 'docs/index.md', 1, 120],
  ['E36', 'chorais', 'docs/DOCUMENTATION_GUIDE.md', 1, 95],
  ['E37', 'chorais', 'docs/documentation needs.md', 1, 125],
  ['E38', 'chorais', 'docs/adr/ADR-0099-common-resolution-vocabulary.md', 1, 100],
  ['E39', 'chorais', 'docs/providers/capabilities.md', 1, 35],
  ['E40', 'chorais', 'docs/scena/effective_ir.md', 1, 35],
  ['E41', 'chorais', 'docs/runtime/envelopes.md', 1, 65],
  ['E42', 'chorais', 'docs/runtime/metadata.md', 1, 60],
  ['E43', 'chorais', 'docs/installation-and-guides/INSTALL.md', 1, 90],
  ['X01', 'lattice', 'design-concerns/documentation-invariants.md', 1, 180],
  ['X02', 'lattice', 'design-concerns/lattice-theme.md', 1, 185],
  ['X03', 'website', 'lattice/README.md', 1, 110],
  ['X04', 'website', 'lattice/publication-policy.json', 1, 130],
  ['X05', 'website', 'lattice/site.js', 1, 80],
  ['X06', 'website', 'lattice/site.css', 1, 10],
  ['X07', 'website', '.github/workflows/pages.yml', 1, 60]
];

const evidence = selections.map(([id, repository, path, start, end]) => {
  const repositoryRoot = repository === 'chorais' ? root : resolve(root, '..', repository);
  const bytes = readFileSync(resolve(repositoryRoot, path));
  const lines = bytes.toString('utf8').split(/\r?\n/);
  const file = files.find(item => repository === 'chorais' && item.path === path);
  if (file) file.semantic_review = 'SelectedPassagesReviewed';
  return {
    id, repository, path, start_line: start, end_line: Math.min(end, lines.length),
    sha256: hash(bytes),
    role: repository === 'chorais' ? 'primary-corpus-evidence' : 'comparison-only-not-inherited-policy',
    excerpt: lines.slice(start - 1, end).join('\n')
  };
});

const countBy = selector => {
  const counts = {};
  for (const file of files) {
    const key = selector(file);
    counts[key] = (counts[key] ?? 0) + 1;
  }
  return counts;
};
const duplicateMap = new Map();
for (const file of files) {
  if (file.bytes === 0) continue;
  const paths = duplicateMap.get(file.sha256) ?? [];
  paths.push(file.path);
  duplicateMap.set(file.sha256, paths);
}
const inventory = {
  commission: 'CHORAIS-DOCS-DISCOVERY-01',
  snapshot_date: '2026-11-30',
  source_revision: git('rev-parse', 'HEAD'),
  scope: roots,
  method: 'Filesystem census of regular files including untracked and ignored source files; caches excluded; symlinks never followed. Titles/statuses are lexical hints, not authority classifications. No files are publication-approved by this census.',
  limitations: ['Selected passages reviewed, not every file semantically interpreted.', 'No runtime, deployment or current test result verification.', 'Excluded caches and symlinks are listed; external linked evidence is not recursively acquired.', 'A full hash identifies working-tree bytes, not a clean-commit assertion.'],
  counts: {
    total_files: files.length,
    by_root: countBy(file => file.path.split('/')[0]),
    by_collection: countBy(file => file.path.split('/').slice(0, 2).join('/')),
    history_by_series: countBy(file => file.path.startsWith('.fugue/history/')
      ? file.path.split('/').slice(0, 3).join('/') : 'outside-history'),
    by_path_class_hint: countBy(file => file.path_class_hint),
    by_corpus: countBy(file => file.corpus),
    by_review_state: countBy(file => file.semantic_review),
    untracked_files: files.filter(file => !file.tracked).length
  },
  empty_directories: emptyDirectories,
  excluded_entries: exclusions,
  exact_duplicate_groups: [...duplicateMap.entries()].filter(([, paths]) => paths.length > 1)
    .map(([sha256, paths]) => ({ sha256, paths, meaning: 'Byte equality only; no authority or supersession inferred.' })),
  files
};
const write = (name, value) => writeFileSync(resolve(output, name), `${JSON.stringify(value, null, 2)}\n`);
write('documentation-inventory.json', inventory);
write('source-evidence.json', {
  commission: inventory.commission,
  citation_policy: 'E identifiers refer to primary source passages; X identifiers are comparison only. Excerpts retain original statuses; later acts must be resolved separately. Relationships in discovery records are candidates unless explicitly evidenced.',
  evidence
});
console.log(JSON.stringify({ output: relative(root, output), counts: inventory.counts, evidence_records: evidence.length }, null, 2));
