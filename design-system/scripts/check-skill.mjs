// Checks that the agent skill shipped in skills/design-system matches the package:
// valid frontmatter, real export paths, the recipes the plan schema allows and the current look.
// Usage: node scripts/check-skill.mjs
import { readFileSync } from 'node:fs';

const root = new URL('../', import.meta.url);
const skill = readFileSync(new URL('skills/design-system/SKILL.md', root), 'utf8');
const manifest = JSON.parse(readFileSync(new URL('package.json', root), 'utf8'));
const schema = JSON.parse(readFileSync(new URL('system/plan.schema.json', root), 'utf8'));
const errors = [];

const front = skill.match(/^---\n([\s\S]*?)\n---\n/)?.[1] ?? '';
if (!/^name: design-system$/m.test(front)) errors.push('SKILL.md frontmatter must set name: design-system');
const description = front.match(/^description: (.+)$/m)?.[1] ?? '';
if (description.length < 50 || description.length > 1024) errors.push('SKILL.md description must be 50 to 1024 characters');

if (!manifest.files.includes('skills')) errors.push('package.json files must include skills');
for (const [, path] of skill.matchAll(/(?:pkg:)?@hugocxl\/design-system\/([a-z.-]+)/g)) {
  if (!(`./${path}` in manifest.exports)) errors.push(`SKILL.md names @hugocxl/design-system/${path}, which the package does not export`);
}

const recipes = skill.match(/\*\*Pick a recipe\*\* \(([^)]+)\)/)?.[1].match(/`([a-z]+)`/g)?.map(r => r.slice(1, -1)) ?? [];
if (recipes.join() !== schema.properties.recipe.enum.join()) errors.push(`SKILL.md recipes (${recipes}) differ from the plan schema (${schema.properties.recipe.enum})`);

// The skill describes the current look: the three faces, one weight, Night by default, and
// nothing from the look it replaced.
for (const face of ['Hedvig Letters Serif', 'Hedvig Letters Sans', 'JetBrains Mono']) {
  if (!skill.includes(face)) errors.push(`SKILL.md must name ${face}`);
}
if (!/one weight/i.test(skill)) errors.push('SKILL.md must state the one-weight rule');
if (!/data-theme="light"/.test(skill)) errors.push('SKILL.md must say Paper is data-theme="light"');
for (const [pattern, what] of [[/\bAllo\b/, 'Allo'], [/data-theme=["']?dark/, 'a dark data-theme'], [/\bfield\b layout|data-layout/, 'the field layout'], [/cranberry points|orange accent/i, 'the old accent']]) {
  if (pattern.test(skill)) errors.push(`SKILL.md still mentions ${what}`);
}
if (/\bAllo\b/.test(readFileSync(new URL('system/ds.css', root), 'utf8'))) errors.push('system/ds.css still mentions Allo');

if (errors.length) {
  console.error(errors.join('\n'));
  process.exit(1);
}
console.log('skills/design-system/SKILL.md matches the package.');
