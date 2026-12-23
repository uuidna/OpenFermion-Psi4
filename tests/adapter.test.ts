import test from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { quantumlibMetadata, REPOSITORY, tutorialHydrogen } from "../src/index.ts";

const noPsi4 = spawnSync("psi4", ["--version"]).error
  ? "psi4 executable not on PATH (Psi4 is distributed through conda); openfermionpsi4.run_psi4 needs it"
  : false;

test(`${REPOSITORY} TypeScript adapter names upstream OpenFermion-Psi4 and rejects bad input`, () => {
  assert.equal(quantumlibMetadata().package, "openfermionpsi4");
  assert.throws(() => tutorialHydrogen(0), /positive/);
});

test(`${REPOSITORY} TypeScript adapter computes H2 through Psi4`, { skip: noPsi4 }, () => {
  const h2 = tutorialHydrogen(0.7414);
  assert.ok(Math.abs(h2.molecule.hartreeFock - -1.1167) < 1e-3);
  assert.ok(Math.abs(h2.molecule.fci - -1.1373) < 1e-3);
});
