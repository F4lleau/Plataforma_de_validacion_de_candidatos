import { describe, expect, it } from "vitest";
import { listOptions } from "./list-options";
import type { Election, Office, Municipality, Module } from "./management.service";

const elections: Election[] = [1, 2, 3].map((id) => ({
  id, name: `Elección ${id}`, active: true, election_type: "interna",
  election_date: "2027-01-01", loading_opens: null, loading_closes: null,
}));
const offices: Office[] = [10, 20, 30].map((id) => ({
  id, code: `cargo-${id}`, name: `Cargo ${id}`, active: true,
  office_type_id: 1, scope_type: "municipal", municipality_based: true,
  required_positions: 1, requires_parity: false, requires_alternation: false,
}));
const municipalities: Municipality[] = [100, 200, 300].map((id) => ({
  id, name: `Localidad ${id}`, active: true, department: null, indec_code: null,
  population: null, electoral_category: null, council_titular_count: null,
  council_substitute_count: null,
}));
const modules: Module[] = [
  { election_id: 1, office_id: 10, municipality_id: 100, enabled: true },
  { election_id: 1, office_id: 10, municipality_id: 200, enabled: true },
  { election_id: 1, office_id: 20, municipality_id: 300, enabled: true },
  { election_id: 2, office_id: 30, municipality_id: 200, enabled: true },
  { election_id: 3, office_id: 30, municipality_id: 300, enabled: false },
];

describe("opciones de listas según los módulos asignados", () => {
  it("muestra varias elecciones, varios cargos y varias localidades sin duplicados", () => {
    const options = listOptions(false, elections, offices, municipalities, modules, 1, 10);
    expect(options.elections.map((e) => e.id)).toEqual([1, 2]);
    expect(options.offices.map((o) => o.id)).toEqual([10, 20]);
    expect(options.municipalities.map((m) => m.id)).toEqual([100, 200]);
  });
  it("no mezcla cargos ni localidades de otras elecciones o cargos", () => {
    const options = listOptions(false, elections, offices, municipalities, modules, 2, 30);
    expect(options.offices.map((o) => o.id)).toEqual([30]);
    expect(options.municipalities.map((m) => m.id)).toEqual([200]);
    expect(listOptions(false, elections, offices, municipalities, modules, 1, 20)
      .municipalities.map((m) => m.id)).toEqual([300]);
  });
  it("actualiza las opciones al recibir nuevas asignaciones y al revocarlas", () => {
    expect(listOptions(false, elections, offices, municipalities, [], 1, 10).elections).toEqual([]);
    expect(listOptions(false, elections, offices, municipalities, modules, 1, 10).elections).toHaveLength(2);
    expect(listOptions(false, elections, offices, municipalities, modules.map((m) => ({ ...m, enabled: false })), 1, 10).offices).toEqual([]);
  });
  it("conserva el catálogo activo del ADMIN aunque no tenga módulos personales", () => {
    const options = listOptions(true, elections, offices, municipalities, [], 1, 10);
    expect(options.elections).toHaveLength(3);
    expect(options.offices).toHaveLength(3);
  });
});
