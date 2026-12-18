import { assertProofReceipt, callQpuTool, callQpuToolExpectError, DEFAULT_ENDPOINT, listQpuTools, type McpToolReply } from "./mcp-client.ts";

export const REPOSITORY = "OpenFermion-Psi4";
export const QPU_ENDPOINT = DEFAULT_ENDPOINT;

export { assertProofReceipt, callQpuTool, callQpuToolExpectError, listQpuTools, type McpToolReply };

export async function getQuantumlibEntry() {
  return callQpuTool<{"repositories": Array<{"name": string; "sealed": boolean; "compute": {"origin": string}; "implementedHere": string[]; "tools": string[]}>}>(
    "quantumlib",
    { repository: REPOSITORY, documentation: true },
  );
}

export async function runModelProbe() {
  return callQpuTool("chemistry-simulation", { bond_length: 0.7 });
}
