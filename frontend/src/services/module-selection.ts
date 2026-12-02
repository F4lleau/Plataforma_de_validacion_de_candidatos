import type { Module, Office } from "./management.service";

export function addModuleSelection(existing: Module[], electionIds: number[], offices: Pick<Office, "id" | "municipality_based">[], municipalityIds: number[]): Module[] {
  if (!electionIds.length || !offices.length || (offices.some((o) => o.municipality_based) && !municipalityIds.length)) {
    throw new Error("Seleccioná elecciones, cargos y localidades para los cargos municipales.");
  }
  const key = (m: Module) => `${m.election_id}:${m.office_id}:${m.municipality_id}`;
  const result = new Map(existing.map((m) => [key(m), m]));
  for (const election_id of electionIds) {
    for (const office of offices) {
      for (const municipality_id of office.municipality_based ? municipalityIds : [null]) {
        const module = { election_id, office_id: office.id, municipality_id, enabled: true };
        result.set(key(module), module);
      }
    }
  }
  return [...result.values()];
}
