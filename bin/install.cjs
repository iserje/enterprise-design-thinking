#!/usr/bin/env node
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const crypto = require('node:crypto');

const source = path.resolve(__dirname, '..');
const target = path.join(os.homedir(), '.bob', 'skills', 'enterprise-design-thinking');
const files = ['SKILL.md', 'README.md', 'references/toolkit.md', 'scripts/import_sources.py'];

function install() {
  // A development checkout can already provide the installed skill through links.
  if (files.every(file => fs.existsSync(path.join(target, file)) &&
      fs.readFileSync(path.join(source, file)).equals(fs.readFileSync(path.join(target, file))))) {
    console.log('Skill is up to date at', target);
    return;
  }
  for (const relative of ['.', 'scripts', 'references', ...files]) {
    const destination = path.join(target, relative);
    if (fs.lstatSync(destination, { throwIfNoEntry: false })?.isSymbolicLink()) {
      throw new Error('Linked development installation detected. Update its checkout: ' + destination);
    }
  }
  for (const file of files) {
    const destination = path.join(target, file);
    fs.mkdirSync(path.dirname(destination), { recursive: true });
    const temp = destination + '.' + crypto.randomUUID();
    try {
      fs.copyFileSync(path.join(source, file), temp);
      fs.renameSync(temp, destination);
    } finally {
      fs.rmSync(temp, { force: true });
    }
  }
  console.log('Installed Enterprise Design Thinking at', target);
}

try {
  const args = process.argv.slice(2);
  if (args.some(arg => arg !== '--skip-library')) {
    throw new Error('Usage: install-edt [--skip-library]');
  }
  install();
  if (!args.includes('--skip-library')) {
    console.log('Checking the offline toolkit library...');
    const { spawnSync } = require('node:child_process');
    const result = spawnSync('python3', [path.join(target, 'scripts/import_sources.py'),
      '--download', '--missing-only'], { stdio: 'inherit' });
    if (result.error || result.status !== 0) {
      throw new Error('Skill installed; library build incomplete. Check Python 3, mutool and IBM connectivity, then rerun to resume.');
    }
    console.log('Offline toolkit library ready.');
  }
} catch (error) {
  console.error(error.message);
  process.exitCode = 1;
}
