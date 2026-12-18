import unittest
from openfermion_psi4_qpu.mcp_client import call_tool
from openfermion_psi4_qpu import quantumlib_metadata, tutorial_hydrogen


class OpenFermionPsi4AdapterTests(unittest.TestCase):
    def test_psi4_benchmarks(self) -> None:
        repo = quantumlib_metadata()["structuredContent"]["repositories"][0]
        self.assertEqual(repo["name"], "OpenFermion-Psi4")
        self.assertTrue(repo["sealed"])
        for d in (0.7, 0.8):
            chem = tutorial_hydrogen(d)["structuredContent"]
            self.assertAlmostEqual(chem["molecule"]["bondLength"], d, places=4)
            self.assertLess(chem["molecule"]["hartreeFock"], -1.0)


    def test_full_use_cases(self) -> None:
        from openfermion_psi4_qpu.mcp_client import assert_proof_receipt
        assert_proof_receipt(tutorial_hydrogen(0.7414))
        with self.assertRaises(RuntimeError):
            tutorial_hydrogen(0)


if __name__ == "__main__":
    unittest.main()
