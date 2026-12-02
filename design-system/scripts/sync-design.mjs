// Copies each component specimen from specimens/<name>.tsx into its marked block in DESIGN.md,
// so the code an agent reads is the code the reference page renders live.
// Usage: node scripts/sync-design.mjs [--check]
import { existsSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';

const root = new URL('../', import.meta.url);
const designPath = new URL('DESIGN.md', root);
const design = readFileSync(designPath, 'utf8');
const files = readdirSync(new URL('specimens/', root)).filter(file => file.endsWith('.tsx')).map(file => file.slice(0, -4));
const marked = [...design.matchAll(/<!-- specimen:([a-z-]+) -->/g)].map(m => m[1]);

const missing = marked.filter(id => !files.includes(id));
const unused = files.filter(id => !marked.includes(id));
if (missing.length || unused.length) {
  console.error(`DESIGN.md and specimens/ differ. No file for: ${missing.join(', ') || 'none'}. Not in DESIGN.md: ${unused.join(', ') || 'none'}.`);
  process.exit(1);
}

const code = id => readFileSync(new URL(`specimens/${id}.tsx`, root), 'utf8').replace(/\s+$/, '');
const synced = design.replace(
  /<!-- specimen:([a-z-]+) -->[\s\S]*?<!-- \/specimen -->/g,
  (_, id) => `<!-- specimen:${id} -->\n\`\`\`tsx\n${code(id)}\n\`\`\`\n<!-- /specimen -->`,
);

if (process.argv.includes('--check')) {
  if (synced !== design) {
    console.error('DESIGN.md component code is out of date. Run pnpm run sync.');
    process.exit(1);
  }
  console.log(`DESIGN.md matches ${marked.length} specimens.`);
} else {
  writeFileSync(designPath, synced);
  console.log(`Synced ${marked.length} specimens into DESIGN.md.`);
}
