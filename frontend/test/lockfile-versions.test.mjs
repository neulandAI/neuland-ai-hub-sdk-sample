// Fails when package-lock.json goes back to a version with a known security hole.
// Run from frontend/: node --test test/lockfile-versions.test.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";

const lock = JSON.parse(readFileSync(new URL("../package-lock.json", import.meta.url), "utf8"));

// Lowest safe version per major version in use.
const minimum = {
  "brace-expansion": "1.1.20",
  "cross-spawn": "7.1.1",
  flatted: "3.4.2",
  "js-yaml": "4.3.2",
  lodash: "4.18.1",
  minimatch: "3.1.4",
  picomatch: "4.0.4",
  "source-map-js": "1.2.2",
  zod: "4.6.6",
};

const parts = (version) => version.split(".").map((n) => Number.parseInt(n, 10));

const atLeast = (version, floor) => {
  const [a, b] = [parts(version), parts(floor)];
  const i = a.findIndex((n, index) => n !== b[index]);
  return i === -1 || a[i] > b[i];
};

for (const [name, floor] of Object.entries(minimum)) {
  test(`${name} is at least ${floor}`, () => {
    const found = Object.entries(lock.packages).filter(
      ([path, entry]) =>
        path.endsWith(`node_modules/${name}`) && parts(entry.version)[0] === parts(floor)[0],
    );
    assert.ok(found.length > 0, `${name} ${parts(floor)[0]}.x is not in the lock file`);
    for (const [path, entry] of found) {
      assert.ok(atLeast(entry.version, floor), `${path} is ${entry.version}`);
    }
  });
}
