import test from "node:test";
import assert from "node:assert/strict";
import { assertProofReceipt, callQpuTool, callQpuToolExpectError, getQuantumlibEntry, listQpuTools, REPOSITORY, runModelProbe } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter connects cleanly and tests all mapped tools`, async () => {
  const { tools } = await listQpuTools();
  assert.ok(tools.some((t) => t.name === "chemistry-simulation"));
  const meta = await getQuantumlibEntry();
  assert.equal(meta.structuredContent.repositories[0].sealed, true);
  assertProofReceipt(meta);

  for (const d of [0.7, 0.7414, 1.5]) {
    const r = await callQpuTool("chemistry-simulation", { bond_length: d });
    assertProofReceipt(r);
    assert.equal((r.structuredContent.molecule as { bondLength: number }).bondLength, d);
  }
  await callQpuToolExpectError("chemistry-simulation", { bond_length: 0 });
});
