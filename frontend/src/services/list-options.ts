import type { Election, Office, Municipality, Module } from "./management.service";

export function listOptions(
  admin: boolean,
  elections: Election[],
  offices: Office[],
  municipalities: Municipality[],
  modules: Module[],
  electionId: number,
  officeId: number,
) {
  const enabled = modules.filter((m) => m.enabled);
  return {
    elections: elections.filter((e) => e.active &&
      (admin || enabled.some((m) => m.election_id === e.id))),
    offices: offices.filter((o) => o.active && (admin || enabled.some(
      (m) => m.election_id === electionId && m.office_id === o.id,
    ))),
    municipalities: municipalities.filter((v) => v.active && (admin || enabled.some(
      (m) => m.election_id === electionId && m.office_id === officeId && m.municipality_id === v.id,
    ))),
  };
}
