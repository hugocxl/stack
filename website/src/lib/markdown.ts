// Turns a package's Markdown guide into plain data at build time: sections of paragraphs,
// lists, code and tables. DocBody draws that data with @hugocxl/components, so the browser
// never loads a Markdown parser.
import { marked, type Token, type Tokens } from "marked";

export type DocBlock = { kind: "html"; html: string } | { kind: "code"; code: string; lang?: string } | { kind: "table"; head: string[]; rows: string[][] } | { kind: "specimen"; id: string };
export type DocSection = { id?: string; heading?: string; blocks: DocBlock[] };

const slug = (text: string) => text.toLowerCase().replace(/[^\w\s-]/g, "").replace(/\s/g, "-");

/** Parse Markdown into sections at each `##`. `link` rewrites relative links. */
export function parseDoc(source: string, link: (href: string) => string = (href) => href) {
  // YAML front matter is data for tools, not prose.
  const tokens = marked.lexer(source.replace(/^---\n[\s\S]*?\n---\n/, ""));
  let skipCode = false;
  let title = "Docs";
  const renderer = new marked.Renderer();
  renderer.link = function ({ href, title: t, tokens: inner }) {
    return `<a href="${link(href)}"${t ? ` title="${t}"` : ""}>${this.parser.parseInline(inner)}</a>`;
  };
  const inline = (text: string) => marked.parseInline(text, { renderer }) as string;
  const sections: DocSection[] = [{ blocks: [] }];
  for (const token of tokens as Token[]) {
    if (token.type === "heading" && token.depth === 1) title = token.text;
    else if (token.type === "heading" && token.depth === 3) sections.at(-1)!.blocks.push({ kind: "html", html: `<h3 id="${slug(token.text)}">${inline(token.text)}</h3>` });
    else if (token.type === "heading" && token.depth === 2) sections.push({ id: slug(token.text), heading: token.text, blocks: [] });
    else if (token.type === "html" && /<!-- specimen:([a-z-]+) -->/.test(token.raw)) {
      // A live specimen; its code block follows and is shown in the specimen's Code tab.
      sections.at(-1)!.blocks.push({ kind: "specimen", id: token.raw.match(/<!-- specimen:([a-z-]+) -->/)![1] });
      skipCode = true;
    } else if (token.type === "html" && /<!-- \/specimen -->/.test(token.raw)) continue;
    else if (token.type === "code") {
      if (skipCode) skipCode = false;
      else sections.at(-1)!.blocks.push({ kind: "code", code: token.text, lang: token.lang });
    }
    else if (token.type === "table") {
      const table = token as Tokens.Table;
      sections.at(-1)!.blocks.push({ kind: "table", head: table.header.map((cell) => inline(cell.text)), rows: table.rows.map((row) => row.map((cell) => inline(cell.text))) });
    } else if (token.type !== "space") {
      const html = marked.parser(Object.assign([token], { links: (tokens as unknown as { links: object }).links }) as never, { renderer }) as string;
      sections.at(-1)!.blocks.push({ kind: "html", html });
    }
  }
  return { title, sections: sections.filter((section) => section.heading || section.blocks.length) };
}
