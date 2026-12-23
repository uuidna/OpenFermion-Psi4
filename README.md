# OpenFermion-Psi4 · QPU Adapter

OpenFermion plugin to interface with the electronic structure package Psi4.

- **Upstream model**: <https://github.com/quantumlib/OpenFermion-Psi4>
- **Primary language**: Python
- **Computed by**: the upstream `openfermionpsi4` package with Psi4, locally (`tutorial_hydrogen`: H2 STO-3G Hartree–Fock and FCI; needs the `psi4` executable, distributed through conda); no network call

## Test

```bash
npm run test:native   # PYTHONPATH=src ${PYTHON:-python3} -m unittest discover -s tests -v (Python ≥ 3.10 with openfermionpsi4 installed)
npm test              # node --test tests/adapter.test.ts
```
