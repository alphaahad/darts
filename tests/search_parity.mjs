// Parity check for the shared search implementation (site/src/assets/search.js).
// tests/search-fixtures.json was generated from this JS implementation against
// tests/search-index-sample.json; the Python port in api/_search.py is checked
// against the same fixtures by tests/test_search_parity.py.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const { search } = require(join(here, "..", "site", "src", "assets", "search.js"));

const items = JSON.parse(readFileSync(join(here, "search-index-sample.json"), "utf8"));
const fixtures = JSON.parse(readFileSync(join(here, "search-fixtures.json"), "utf8"));

const failures = [];
for (const { query, top } of fixtures) {
  const got = search(items, query).slice(0, 5).map((it) => it.id);
  try {
    assert.deepEqual(got, top);
  } catch {
    failures.push({ query, expected: top, got });
  }
}

for (const f of failures) {
  console.error(`FAIL ${JSON.stringify(f.query)}\n  expected ${JSON.stringify(f.expected)}\n  got      ${JSON.stringify(f.got)}`);
}
if (failures.length) {
  console.error(`\n${failures.length} of ${fixtures.length} search fixtures failed.`);
  process.exit(1);
}
console.log(`search.js: all ${fixtures.length} fixtures passed.`);
