#!/usr/bin/env node
import { readFileSync, readdirSync, realpathSync, statSync } from "node:fs";
import { dirname, isAbsolute, relative, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const failures = [];
const fail = (file, message) => failures.push(`${relative(root, file)}: ${message}`);
const object = value => value !== null && typeof value === "object" && !Array.isArray(value);
const text = value => typeof value === "string" && value.trim().length > 0;

function json(file) {
  try {
    return JSON.parse(readFileSync(file, "utf8"));
  } catch (error) {
    fail(file, error.message);
    return null;
  }
}

// This repository uses flat frontmatter with scalar/JSON-array fields and
// YAML block descriptions. Unknown native metadata remains unrestricted.
function frontmatter(file) {
  const source = readFileSync(file, "utf8").replace(/^\uFEFF/, "").replace(/\r\n?/g, "\n");
  const lines = source.split("\n");
  const end = lines.indexOf("---", 1);
  if (lines[0] !== "---" || end < 0) {
    throw new Error("missing or unterminated frontmatter");
  }
  const fields = new Map();
  for (let i = 1; i < end; i++) {
    const line = lines[i];
    if (!line.trim() || line.trimStart().startsWith("#")) continue;
    const match = /^([A-Za-z][A-Za-z0-9_-]*):(?:\s+(.*))?$/.exec(line);
    if (!match) throw new Error(`invalid top-level frontmatter on line ${i + 1}`);
    const key = match[1].replace(/[-_]([a-z])/g, (_, letter) => letter.toUpperCase());
    if (fields.has(key)) throw new Error(`duplicate frontmatter field ${match[1]}`);
    const block = [];
    while (i + 1 < end && (/^\s/.test(lines[i + 1]) || !lines[i + 1].trim())) {
      block.push(lines[++i]);
    }
    fields.set(key, { raw: match[2] ?? "", block });
  }
  function get(key) {
    const field = fields.get(key);
    if (!field) return undefined;
    const raw = field.raw.trim();
    if (/^[>|][+-]?$/.test(raw)) {
      const nonempty = field.block.filter(line => line.trim());
      const indent = Math.min(...nonempty.map(line => line.match(/^\s*/)[0].length));
      const body = field.block.map(line => line.slice(Number.isFinite(indent) ? indent : 0));
      return raw.startsWith(">") ? body.join(" ").trim() : body.join("\n").trimEnd();
    }
    if (field.block.length && field.block.some(line => line.trim())) {
      throw new Error(`${key} needs a scalar or inline array in the static catalog`);
    }
    if (raw.startsWith('"') || raw.startsWith("[")) return JSON.parse(raw);
    if (raw.startsWith("'")) {
      if (!raw.endsWith("'")) throw new Error(`unterminated quoted ${key}`);
      return raw.slice(1, -1).replace(/''/g, "'");
    }
    if (/^(true|false)$/.test(raw)) return raw === "true";
    if (/^(null|~)$/.test(raw) || !raw) return null;
    return raw;
  }
  return { get, body: lines.slice(end + 1).join("\n"), source };
}

const packageFile = resolve(root, "package.json");
const pkg = json(packageFile);
const pluginFile = resolve(root, "plugin.json");
const plugin = json(pluginFile);
if (!object(pkg)) {
  fail(packageFile, "expected an npm package object");
} else {
  if (!text(pkg.name) || !/^(?:@[a-z0-9._-]+\/)?[a-z0-9][a-z0-9._-]*$/.test(pkg.name)) {
    fail(packageFile, "name must be a valid native package name");
  }
  if (!text(pkg.version) || !/^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$/.test(pkg.version)) {
    fail(packageFile, "version must be a semantic version");
  }
  if (!object(pkg.omp) || Object.keys(pkg.omp).length !== 0) {
    fail(packageFile, "this content-only native package must declare omp: {} without executable entries");
  }
  for (const key of ["dependencies", "optionalDependencies", "peerDependencies", "devDependencies", "bundledDependencies"]) {
    if (pkg[key] && Object.keys(pkg[key]).length) fail(packageFile, `${key} must remain empty`);
  }
  if (pkg.bin || pkg.main) fail(packageFile, "content-only package must not declare a runtime entrypoint");
  if (!Array.isArray(pkg.files) || pkg.files.some(path => !text(path) || isAbsolute(path) || path.split(/[\\/]/).includes(".."))) {
    fail(packageFile, "files must explicitly include repository-relative content paths");
  }
  if (object(pkg.scripts)) {
    for (const key of ["preinstall", "install", "postinstall", "prepare", "prepack", "postpack"]) {
      if (pkg.scripts[key]) fail(packageFile, `${key} must not execute on install or packaging`);
    }
  }
}
if (!object(plugin) || plugin.name !== pkg?.name || plugin.version !== pkg?.version) {
  fail(pluginFile, "plugin name/version must agree with the native package");
}
if (typeof plugin?.$schema === "string" && plugin.$schema.startsWith("https://agent-plugins.org/schemas/")) {
  fail(pluginFile, "strict Agent Plugins discovery rejects the hidden-skill metadata; use the conventional native format");
}

function bundled(file) {
  const path = relative(root, file).split(sep).join("/");
  return Array.isArray(pkg?.files) && pkg.files.some(entry => {
    const base = entry.replace(/^\.\//, "").replace(/\/$/, "");
    return path === base || path.startsWith(`${base}/`);
  });
}

function asset(file, owner = file) {
  try {
    const actual = realpathSync(file);
    const path = relative(root, actual);
    if (path === ".." || path.startsWith(`..${sep}`) || isAbsolute(path)) {
      fail(owner, `asset escapes the package: ${file}`);
      return false;
    }
    if (!bundled(file)) fail(owner, `asset is omitted from package files: ${relative(root, file)}`);
    return statSync(file);
  } catch (error) {
    fail(owner, `missing/unreadable bundled asset ${relative(root, file)} (${error.code ?? error.message})`);
    return false;
  }
}

const skills = new Map();
const markdown = new Set();
const skillRoot = resolve(root, "skills");
try {
  for (const entry of readdirSync(skillRoot, { withFileTypes: true })) {
    if (entry.name.startsWith(".") || !entry.isDirectory()) continue;
    const file = resolve(skillRoot, entry.name, "SKILL.md");
    if (!asset(file)) continue;
    try {
      const fm = frontmatter(file);
      const name = fm.get("name");
      const description = fm.get("description");
      if (!text(name) || name !== entry.name || /[/\\]/.test(name)) fail(file, "name must match its one-level skill directory");
      if (!text(description)) fail(file, "native OMP requires a nonempty description");
      if (!fm.body.trim()) fail(file, "skill instructions must not be empty");
      for (const key of ["disableModelInvocation", "hide", "enabled", "alwaysApply"]) {
        const value = fm.get(key);
        if (value !== undefined && typeof value !== "boolean") fail(file, `${key} must be boolean`);
      }
      if (fm.get("enabled") === false) fail(file, "bundled skills must remain discoverable");
      const hidden = fm.get("disableModelInvocation") === true || fm.get("hide") === true;
      if (hidden !== (entry.name !== "setup-pstack")) fail(file, "preserve manual-only skills and the visible setup-pstack entry");
      if (skills.has(name)) fail(file, `duplicate skill name ${name}`);
      skills.set(name, dirname(file));
      markdown.add(file);
    } catch (error) {
      fail(file, error.message);
    }
  }
} catch (error) {
  fail(skillRoot, error.message);
}
if (!skills.size) fail(skillRoot, "native skill catalog is empty");
for (const name of ["poteto-mode", "setup-pstack"]) {
  if (!skills.has(name)) fail(skillRoot, `required entry skill ${name} is missing`);
}

const agentRoot = resolve(root, "agents");
const agentNames = new Set();
try {
  for (const entry of readdirSync(agentRoot, { withFileTypes: true })) {
    if (!entry.isFile() || !entry.name.endsWith(".md")) continue;
    const file = resolve(agentRoot, entry.name);
    if (!asset(file)) continue;
    try {
      const fm = frontmatter(file);
      const name = fm.get("name");
      if (!text(name) || ["main", "sub"].includes(name?.trim().toLowerCase())) fail(file, "agent name must be nonempty and not reserved");
      if (!text(fm.get("description")) || !fm.body.trim()) fail(file, "agent needs a description and system prompt");
      if (agentNames.has(name)) fail(file, `duplicate agent name ${name}`);
      agentNames.add(name);
      const model = fm.get("model");
      if (model !== undefined && model !== null) {
        const selectors = Array.isArray(model) ? model : typeof model === "string" ? model.split(",").map(value => value.trim()) : [];
        if (!selectors.length || selectors.some(value => !text(value) || !/^[^\s/@,]+\/[^\s,]+$/.test(value))) {
          fail(file, "native model fields must use exact provider/id selectors, not Cursor slugs or auto/inherit-parent");
        }
      }
      markdown.add(file);
    } catch (error) {
      fail(file, error.message);
    }
  }
} catch (error) {
  fail(agentRoot, error.message);
}
for (const name of ["poteto-agent", "comment-sicko"]) {
  if (!agentNames.has(name)) fail(agentRoot, `required bundled agent ${name} is missing`);
}

for (const path of ["skills/poteto-mode/references/omp.md", "skills/poteto-mode/worker.md", "skills/setup-pstack/references/omp.md", "docs/harness/omp.md"]) {
  const file = resolve(root, path);
  if (asset(file)) markdown.add(file);
}

// Check native installation links and concrete skill asset URIs without
// traversing the older cross-harness documentation or treating samples as files.
for (const file of markdown) {
  const source = readFileSync(file, "utf8");
  const targets = [];
  for (const match of source.matchAll(/\]\(([^\s)]+)(?:\s+"[^"]*")?\)/g)) {
    if (file !== resolve(root, "docs/harness/omp.md") && file !== resolve(root, "skills/poteto-mode/references/omp.md")) continue;
    const target = match[1];
    if (/[<>{}*]/.test(target) || /^(?:[a-z][a-z0-9+.-]*:|\/|#)/i.test(target)) continue;
    const path = target.split(/[?#]/, 1)[0];
    if (path) {
      try { targets.push(resolve(dirname(file), decodeURIComponent(path))); }
      catch { fail(file, `invalid encoded link ${target}`); }
    }
  }
  for (const match of source.matchAll(/skill:\/\/([^\s`"'()[\]{},;]+)/g)) {
    const uri = match[1].replace(/[.!?]+$/, "");
    if (/[<>*]/.test(uri)) continue;
    const [name, ...parts] = uri.split("/");
    const base = skills.get(name);
    if (!base) continue;
    if (parts.includes("..") || parts.includes(".")) {
      fail(file, `skill URI traversal is not supported: ${uri}`);
    } else if (parts.length) {
      targets.push(resolve(base, ...parts));
    }
  }
  for (const target of targets) asset(target, file);
}

if (failures.length) {
  console.error(failures.join("\n"));
  process.exitCode = 1;
} else {
  console.log(`OMP package catalog: ${skills.size} skills (${skills.size - 1} manual-only), ${agentNames.size} agents; bundled links resolve.`);
}
