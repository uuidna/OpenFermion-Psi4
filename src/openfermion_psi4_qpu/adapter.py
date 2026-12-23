"""H2 STO-3G electronic structure computed locally with the upstream openfermionpsi4 package and Psi4."""

from __future__ import annotations

import shutil
import tempfile
from importlib.metadata import version
from typing import Any

REPOSITORY = "OpenFermion-Psi4"
UPSTREAM = "https://github.com/quantumlib/OpenFermion-Psi4"


def tutorial_hydrogen(bond_length: float = 0.7) -> dict[str, Any]:
    """Psi4 Hartree-Fock and FCI for H2/STO-3G through openfermionpsi4.run_psi4 (needs the psi4 executable)."""
    if not bond_length > 0:
        raise ValueError(f"bond_length must be positive, got {bond_length}")
    if shutil.which("psi4") is None:
        raise RuntimeError("psi4 executable not on PATH; install Psi4 (conda install -c conda-forge psi4)")
    from openfermion import MolecularData
    from openfermionpsi4 import run_psi4

    with tempfile.TemporaryDirectory() as data_directory:
        molecule = MolecularData([("H", (0, 0, 0)), ("H", (0, 0, bond_length))], "sto-3g", 1, 0, data_directory=data_directory)
        molecule = run_psi4(molecule, run_scf=True, run_fci=True, delete_output=True)
    return {
        "repository": REPOSITORY,
        "molecule": {
            "geometry": molecule.geometry,
            "bondLength": bond_length,
            "basis": molecule.basis,
            "multiplicity": molecule.multiplicity,
            "charge": molecule.charge,
            "nuclearRepulsion": float(molecule.nuclear_repulsion),
            "hartreeFock": float(molecule.hf_energy),
            "fci": float(molecule.fci_energy),
        },
        "openfermionpsi4": version("openfermionpsi4"),
    }


def quantumlib_metadata() -> dict[str, Any]:
    return {
        "repository": REPOSITORY,
        "upstream": UPSTREAM,
        "package": "openfermionpsi4",
        "version": version("openfermionpsi4"),
        "functions": ["tutorial_hydrogen"],
    }
