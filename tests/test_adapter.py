import shutil
import unittest

from openfermion_psi4_qpu import quantumlib_metadata, tutorial_hydrogen

PSI4 = shutil.which("psi4")
NO_PSI4 = "psi4 executable not on PATH (Psi4 is distributed through conda); openfermionpsi4.run_psi4 needs it"


class OpenFermionPsi4AdapterTests(unittest.TestCase):
    def test_metadata_names_upstream_package(self) -> None:
        meta = quantumlib_metadata()
        self.assertEqual(meta["repository"], "OpenFermion-Psi4")
        self.assertEqual(meta["package"], "openfermionpsi4")

    @unittest.skipUnless(PSI4, NO_PSI4)
    def test_tutorial_hydrogen_energies(self) -> None:
        mol = tutorial_hydrogen(0.7414)["molecule"]
        self.assertAlmostEqual(mol["bondLength"], 0.7414, places=4)
        self.assertAlmostEqual(mol["hartreeFock"], -1.1167, places=3)
        self.assertAlmostEqual(mol["fci"], -1.1373, places=3)

    @unittest.skipUnless(PSI4, NO_PSI4)
    def test_tutorial_bond_lengths(self) -> None:
        for d in (0.7, 0.8):
            mol = tutorial_hydrogen(d)["molecule"]
            self.assertAlmostEqual(mol["bondLength"], d, places=4)
            self.assertLess(mol["fci"], mol["hartreeFock"])

    @unittest.skipIf(PSI4, "psi4 is installed")
    def test_missing_psi4_is_reported(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "psi4 executable not on PATH"):
            tutorial_hydrogen(0.7414)

    def test_rejects_bad_input(self) -> None:
        with self.assertRaises(ValueError):
            tutorial_hydrogen(0)

    def test_no_network_client_remains(self) -> None:
        import importlib.util

        self.assertIsNone(importlib.util.find_spec("openfermion_psi4_qpu.mcp_client"))


if __name__ == "__main__":
    unittest.main()
