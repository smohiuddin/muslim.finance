#!/usr/bin/env node
/**
 * Build deployable ./dist:
 * 1) copy public static site (homepage + guides)
 * 2) copy plan React build into dist/peace/ (Financial Peace intro + Plan app)
 */
import { cpSync, mkdirSync, rmSync, existsSync, readdirSync, statSync } from "node:fs";
import { join } from "node:path";
import { spawnSync } from "node:child_process";

const root = new URL("..", import.meta.url).pathname;
const dist = join(root, "dist");
const planDir = join(root, "plan");
const planOut = join(planDir, "dist");

const SKIP_TOP = new Set([
  ".git",
  ".github",
  "dist",
  "scripts",
  "docs",
  "plan",
  "mockups",
  "mock",
  "peace", // replaced by plan build output
  "node_modules",
  "wrangler.toml",
  "package.json",
  "package-lock.json",
  "Gemfile",
  "README.md",
  "_config.yml",
  ".gitignore",
  ".nojekyll",
  ".node-version",
]);

console.log("prepare-dist: building plan app…");
const built = spawnSync("npm", ["run", "build"], {
  cwd: planDir,
  stdio: "inherit",
  shell: process.platform === "win32",
});
if (built.status !== 0) {
  console.error("prepare-dist: plan build failed");
  process.exit(built.status || 1);
}
if (!existsSync(join(planOut, "index.html"))) {
  console.error("prepare-dist: missing plan/dist/index.html");
  process.exit(1);
}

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

cpSync(planOut, join(dist, "peace"), { recursive: true });

if (!existsSync(join(dist, "index.html"))) {
  console.error("prepare-dist: missing index.html in dist/");
  process.exit(1);
}
if (!existsSync(join(dist, "peace", "index.html"))) {
  console.error("prepare-dist: missing peace/index.html in dist/");
  process.exit(1);
}

console.log("prepare-dist: wrote", dist);
