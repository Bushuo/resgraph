// Explicit build/consumer prerequisite, never an install-time mutation hook.
import {createRequire} from 'node:module';
import {readFileSync, existsSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const require = createRequire(import.meta.url);
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
for (const [name, version, patchName] of [
  ['rescript-nodejs', '17.0.0', 'rescript-nodejs-17.patch'],
  ['@glennsl/rescript-fetch', '0.3.0', 'rescript-fetch-0.3.patch'],
]) {
  const packageFile = require.resolve(`${name}/package.json`);
  const actual = JSON.parse(readFileSync(packageFile, 'utf8')).version;
  if (actual !== version) throw new Error(`Expected ${name}@${version}; found ${actual}`);
  const cwd = path.dirname(packageFile);
  const patch = path.join(root, 'patches', patchName);
  // Already-applied patches are accepted only if the entire reverse patch checks.
  const args = ['--batch', '--force', '-p1', '-i', patch];
  try { execFileSync('patch', [...args, '--dry-run', '--reverse'], {cwd, stdio: 'pipe'}); }
  catch { execFileSync('patch', [...args, '--forward'], {cwd, stdio: 'inherit'}); }
  if (!existsSync(packageFile)) throw new Error(`Missing patched dependency ${name}`);
}
