# OpenFermion-Psi4 · QPU Adapter

OpenFermion plugin to interface with the electronic structure package Psi4.

- **Upstream model**: <https://github.com/quantumlib/OpenFermion-Psi4>
- **Primary language**: Python
- **QPU endpoint**: <https://qpu.uuidna.com/api/mcp>
- **QPU tools**: `chemistry-simulation`
- **QPU register address**: `3f98281f-11f7-4932-88cd-b9159e44d4a8`

## Test

```bash
npm run test:native   # PYTHONPATH=src python3 -m unittest discover -s tests -v
npm test              # node --test tests/adapter.test.ts
```

## Licence

CC-BY-NC-ND-4.0, the licence of the qpu service ([LICENSE](LICENSE)).

## Donate or partner

Donations, and partnerships that apply for grants together with us, go through psg.bg: [psg.bg/grants](https://psg.bg/grants) holds the partnership application. The author can also be supported directly through the links in [.github/FUNDING.yml](.github/FUNDING.yml).
