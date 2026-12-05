#!/usr/bin/env node
/**
 * Copy the public static site into ./dist for Cloudflare Workers assets deploy.
 * Keeps .git / scripts / docs out of the upload (no .assetsignore needed).
 */
import { cpSync, mkdirSync, rmSync, existsSync, readdirSync, statSync } from "node:fs";
import { join } from "node:path";

const root = new URL("..", import.meta.url).pathname;
const dist = join(root, "dist");

const SKIP_TOP = new Set([
  ".git",
  ".github",
  ".assetsignore",
  "dist",
  "scripts",
  "docs",
  "_layouts",
  "node_modules",
  "wrangler.toml",
  "package.json",
  "package-lock.json",
  "Gemfile",
  "README.md",
  "_config.yml",
  ".gitignore",
  ".nojekyll",
]);

rmSync(dist, { recursive: true, force: true });
mkdirSync(dist, { recursive: true });

for (const name of readdirSync(root)) {
  if (SKIP_TOP.has(name)) continue;
  if (name.startsWith(".")) continue;
  if (name.endsWith(".py") || name.endsWith(".toml") || name.endsWith(".md")) continue;
  const from = join(root, name);
  const to = join(dist, name);
  const st = statSync(from);
  if (st.isDirectory() || st.isFile()) {
    cpSync(from, to, { recursive: true });
  }
}

if (!existsSync(join(dist, "index.html"))) {
  console.error("prepare-dist: missing index.html in dist/");
  process.exit(1);
}
if (!existsSync(join(dist, "peace", "index.html"))) {
  console.error("prepare-dist: missing peace/index.html in dist/");
  process.exit(1);
}

console.log("prepare-dist: wrote", dist);
