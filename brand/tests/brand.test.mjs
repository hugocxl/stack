// BRAND.md, the agent skill and the website agree, and the brand never repeats a design token.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';

const read = path => readFileSync(new URL('../' + path, import.meta.url), 'utf8');
const brand = read('BRAND.md');
const skill = read('skills/brand/SKILL.md');
// The brand page lives in the stack website, built from @hugocxl/components.
const site = read('../website/src/pages/brand/index.astro');
const siteContent = read('../website/src/content/brand.tsx');
const pkg = JSON.parse(read('package.json'));
const sections = [...brand.matchAll(/^## (.+)$/gm)].map(match => match[1]);
const pillars = [...brand.matchAll(/^\| (\d\d) \| ([A-Z][a-z]+) \|/gm)].map(match => match[2]);

test('BRAND.md defines every part of the brand, in order', () => {
  assert.deepEqual(sections, ['Positioning', 'Pillars', 'Voice', 'Naming', 'Wordmark', 'Visual identity', 'Imagery', 'Sound', 'Writing formats', 'Checklist']);
});

test('the pillars are the same in BRAND.md, its front matter, the skill and the website', () => {
  assert.deepEqual(pillars, ['Engineering', 'Craft', 'Growth', 'Minimalism', 'Openness']);
  const front = brand.split('---')[1].match(/^pillars: \[(.+)\]$/m)[1].split(', ');
  assert.deepEqual(front, pillars.map(pillar => pillar.toLowerCase()));
  assert.match(skill, new RegExp(pillars.map(pillar => pillar.toLowerCase()).join(', ')));
  // The page lists the pillars as numbered rows, in BRAND.md's order, from its content module.
  assert.match(site, /<LinkList items=\{pillars\} \/>/);
  const rows = [...siteContent.matchAll(/\{ title: "([^"]+)", description:/g)].map(match => match[1]);
  assert.deepEqual(rows.filter(title => pillars.includes(title)), pillars);
});

test('the brand points to the design system instead of repeating its tokens', () => {
  for (const [name, text] of [['BRAND.md', brand], ['SKILL.md', skill]]) {
    assert.doesNotMatch(text, /#[0-9a-f]{3,8}\b/i, `${name} has a hex color`);
    assert.doesNotMatch(text, /--ds-/, `${name} names a design-system custom property`);
  }
  for (const library of ['@hugocxl/design-system', '@hugocxl/icons', '@hugocxl/vectors', '@hugocxl/sounds']) {
    assert.ok(brand.includes(library), `BRAND.md names ${library}`);
    assert.ok(skill.includes(library), `SKILL.md names ${library}`);
  }
});

test('the brand describes the current look, Night, and agrees with the skill on the wordmark', () => {
  for (const face of ['Hedvig Letters Serif', 'Hedvig Letters Sans', 'JetBrains Mono']) assert.ok(brand.includes(face), `BRAND.md names ${face}`);
  for (const [name, text] of [['BRAND.md', brand], ['SKILL.md', skill]]) {
    assert.match(text, /wordmark[\s\S]{0,120}Hedvig Letters\s+Serif/, `${name} sets the wordmark in Hedvig Letters Serif`);
    assert.match(text, /one (yellow )?signal|yellow signal/i, `${name} keeps one signal`);
    assert.doesNotMatch(text, /\bAllo\b|orange accent|cranberry|\bpill\b/i, `${name} still describes the old look`);
  }
});

test('the voice practises what it preaches', () => {
  const avoid = brand.match(/### Words to avoid\n\n(.+)/)[1].match(/\*(.+?)\*/)[1].split(', ');
  assert.ok(avoid.length >= 10);
  const body = [brand.replace(/### Words to avoid[\s\S]*?\n## /, '\n## ').replace(/\| Write \| Not \|[\s\S]*?\n\n/, ''), skill.replace(/\(revolutionary[^)]*\)/, ''), site.replace(/<Table[\s\S]*?\/>/g, '').replace(/Never: [^<]*/, '')].join('\n');
  for (const word of avoid) assert.doesNotMatch(body, new RegExp(`\\b${word}\\b`, 'i'), `"${word}" is on the avoid list`);
  assert.doesNotMatch(body.replace(/<[^>]+>/g, ''), /\w!(\s|$)/, 'no exclamation marks');
});

test('the skill and the package ship what they point to', () => {
  assert.match(skill, /^---\nname: brand\ndescription: .+\n---\n/);
  for (const file of pkg.files) assert.ok(existsSync(new URL('../' + file, import.meta.url)), `${file} is missing`);
  assert.equal(pkg.exports['./BRAND.md'], './BRAND.md');
});

test('the website page is built from the stack: its components, vectors and no raw artwork', () => {
  assert.match(site, /section="brand"/, 'the stack bar marks Brand as current');
  assert.match(site, /from "@hugocxl\/components\/react"/);
  assert.doesNotMatch(site, /<svg|<img|class="ds-/, 'no hand-written artwork or design-system markup');
  assert.ok((site.match(/from "@hugocxl\/vectors\/react\/[\w-]+"/g) ?? []).length >= 1, 'the page has a figure');
});
