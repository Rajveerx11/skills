// Portable, offline import checks. Upstream repository/browser suites are not run here.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

const root = fileURLToPath(new URL('../', import.meta.url));
const cli = path.join(root, 'bin', 'archify.mjs');
const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'archify-import-'));
const run = (...args) => spawnSync(process.execPath, [cli, ...args], {
  cwd: root, encoding: 'utf8', timeout: 30000,
});
try {
  const doctor = run('doctor');
  assert.equal(doctor.status, 0, doctor.stderr || doctor.stdout);
  assert.match(doctor.stdout, /Archify is ready/);
  const demo = run('demo', temp);
  assert.equal(demo.status, 0, demo.stderr || demo.stdout);
  assert.match(fs.readFileSync(path.join(temp, 'archify-demo.html'), 'utf8'), /<svg\b/);
  for (const [type, example] of Object.entries({
    architecture: 'production-deployment.architecture.json',
    workflow: 'release-delivery.workflow.json',
    sequence: 'cache-miss-request.sequence.json',
    dataflow: 'product-analytics.dataflow.json',
    lifecycle: 'deployment-release.lifecycle.json',
  })) {
    const result = run('validate', type, path.join(root, 'examples', example), '--json');
    assert.equal(result.status, 0, `${type}: ${result.stderr || result.stdout}`);
  }
  assert.notEqual(run('validate', 'unsupported', path.join(temp, 'missing.json')).status, 0);
  const invalid = path.join(temp, 'invalid.json');
  fs.writeFileSync(invalid, '{}');
  assert.notEqual(run('validate', 'architecture', invalid, '--json').status, 0);
  console.log('Archify portable import checks passed: doctor, demo, five validators, rejection cases.');
} finally {
  fs.rmSync(temp, { recursive: true, force: true });
}
