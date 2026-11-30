// BRAND.md, the agent skill and the website agree, and the brand never repeats a design token.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';

const read = path => readFileSync(new URL('../' + path, import.meta.url), 'utf8');
const brand = read('BRAND.md');
const skill = read('skills/brand/SKILL.md');
const site = read('website/index.html');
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
  for (const [index, pillar] of pillars.entries()) assert.match(site, new RegExp(`0${index + 1} ${pillar}`));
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

test('the voice practises what it preaches', () => {
  const avoid = brand.match(/### Words to avoid\n\n(.+)/)[1].match(/\*(.+?)\*/)[1].split(', ');
  assert.ok(avoid.length >= 10);
  const body = [brand.replace(/### Words to avoid[\s\S]*?\n## /, '\n## ').replace(/\| Write \| Not \|[\s\S]*?\n\n/, ''), skill.replace(/\(revolutionary[^)]*\)/, ''), site.replace(/<table[\s\S]*?<\/table>/g, '').replace(/Never: [^<]*/, '')].join('\n');
  for (const word of avoid) assert.doesNotMatch(body, new RegExp(`\\b${word}\\b`, 'i'), `"${word}" is on the avoid list`);
  assert.doesNotMatch(body.replace(/<[^>]+>/g, ''), /\w!(\s|$)/, 'no exclamation marks');
});

test('the skill and the package ship what they point to', () => {
  assert.match(skill, /^---\nname: brand\ndescription: .+\n---\n/);
  for (const file of pkg.files) assert.ok(existsSync(new URL('../' + file, import.meta.url)), `${file} is missing`);
  assert.equal(pkg.exports['./BRAND.md'], './BRAND.md');
});

test('the website follows the stack: navigation, sound switch and only stack artwork', () => {
  const masthead = site.match(/<header class="ds-masthead">[\s\S]*?<\/header>/)[0];
  const hrefs = [...masthead.matchAll(/<a[^>]* href="([^"]+)"/g)].map(match => match[1]);
  for (const section of ['../', '../design-system/', '../icons/', '../vectors/', '../sounds/', '../brand/']) assert.ok(hrefs.includes(section), `the masthead reaches ${section}`);
  assert.match(masthead, /<a href="..\/brand\/" aria-current="page">\{\{icon fingerprint\}\}Brand<\/a>/);
  assert.match(site, /<button class="ds-sound" type="button" data-ds-sound aria-label="Sound" aria-pressed="true">\{\{icon volume\}\}\{\{icon volume-off\}\}<\/button>/);
  assert.match(site, /<script type="module" src="\.\.\/design-system\/system\/sounds\.js"><\/script>/);
  assert.doesNotMatch(site.replace(/\{\{(icon|vector) [\w-]+\}\}/g, ''), /<svg|<img/);
  assert.ok((site.match(/\{\{vector [\w-]+\}\}/g) ?? []).length >= 1, 'the page has a figure');
});
