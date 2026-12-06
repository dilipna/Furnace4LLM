// node --test cloudflare/range.test.mjs  (pure parser cases; byte-level checks run against the deployed site
// in scripts/smoke_hosted.py)
import assert from "node:assert/strict";
import { test } from "node:test";
import { parseRange } from "./functions/demo/[file].js";

const S = 1000;

test("absent, other units, malformed and multi-range are ignored (200)", () => {
  for (const h of [null, "", "items=0-1", "bytes=", "bytes=-", "bytes=abc", "bytes=5-2", "bytes=0-1,5-9", "bytes=1-x"]) {
    assert.equal(parseRange(h, S), null, String(h));
  }
});

test("single ranges", () => {
  assert.deepEqual(parseRange("bytes=0-1", S), { start: 0, end: 1 });
  assert.deepEqual(parseRange("bytes=100-199", S), { start: 100, end: 199 });
  assert.deepEqual(parseRange("bytes=900-", S), { start: 900, end: 999 });
  assert.deepEqual(parseRange("bytes=0-", S), { start: 0, end: 999 });
  assert.deepEqual(parseRange("bytes=990-5000", S), { start: 990, end: 999 }); // end clamped
  assert.deepEqual(parseRange("bytes=999-999", S), { start: 999, end: 999 });
  assert.deepEqual(parseRange("BYTES = 3-4", S), { start: 3, end: 4 });
});

test("suffix ranges", () => {
  assert.deepEqual(parseRange("bytes=-100", S), { start: 900, end: 999 });
  assert.deepEqual(parseRange("bytes=-5000", S), { start: 0, end: 999 }); // longer than the file
});

test("unsatisfiable (416)", () => {
  assert.equal(parseRange("bytes=1000-", S), "unsatisfiable");
  assert.equal(parseRange("bytes=1000-2000", S), "unsatisfiable");
  assert.equal(parseRange("bytes=-0", S), "unsatisfiable");
});

test("Studio walkthrough serves byte-exact ranges and HEAD without an upstream length", async () => {
  const { onRequest } = await import("./functions/demo/[file].js");
  const bytes = new TextEncoder().encode("actual-recording-bytes");
  const pending = [];
  const context = (method, file = "studio-journey.webm") => ({
    request: new Request(`https://example.test/demo/${file}`, { method, headers: { Range: "bytes=2-7" } }),
    params: { file },
    env: { ASSETS: { fetch: async () => new Response(bytes, { headers: { "Content-Type": "video/webm" } }) } },
    waitUntil: promise => pending.push(promise),
  });
  for (const format of ["studio-journey.webm", "studio-journey.mp4", "studio-release-d3d6836.webm", "studio-release-d3d6836.mp4"]) {
  const response = await onRequest(context("GET", format));
  assert.equal(response.status, 206);
  assert.equal(response.headers.get("Content-Range"), `bytes 2-7/${bytes.length}`);
  assert.equal(response.headers.get("x-furnace-range"), "function");
  assert.deepEqual(new Uint8Array(await response.arrayBuffer()), bytes.subarray(2, 8));
  await Promise.all(pending);
  const head = await onRequest(context("HEAD", format));
  assert.equal(head.status, 206);
  assert.equal(head.headers.get("Content-Length"), "6");
  assert.equal((await head.arrayBuffer()).byteLength, 0);
  }
});
