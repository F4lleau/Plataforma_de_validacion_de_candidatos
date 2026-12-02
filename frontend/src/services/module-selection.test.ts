import { describe, expect, it } from "vitest";
import { addModuleSelection } from "./module-selection";

describe("asignación múltiple de módulos", () => {
  const offices = [{ id: 10, municipality_based: false }, { id: 20, municipality_based: true }];
  it("combina varias elecciones, cargos y localidades con alcance provincial correcto", () => {
    const modules = addModuleSelection([], [1, 2], offices, [100, 200]);
    expect(modules).toHaveLength(6);
    expect(modules.filter((m) => m.office_id === 10).map((m) => m.municipality_id)).toEqual([null, null]);
    expect(modules.filter((m) => m.office_id === 20).map((m) => [m.election_id, m.municipality_id])).toEqual([[1, 100], [1, 200], [2, 100], [2, 200]]);
  });
  it("conserva permisos existentes, evita duplicados y habilita una combinación seleccionada", () => {
    const existing = [
      { election_id: 1, office_id: 20, municipality_id: 100, enabled: false },
      { election_id: 3, office_id: 10, municipality_id: null, enabled: true },
    ];
    const modules = addModuleSelection(existing, [1], [offices[1]], [100, 200]);
    expect(modules).toHaveLength(3);
    expect(modules[0].enabled).toBe(true);
    expect(modules).toContainEqual(existing[1]);
    expect(existing[0].enabled).toBe(false);
  });
  it("exige localidad solo para cargos municipales", () => {
    expect(() => addModuleSelection([], [1], offices, [])).toThrow("localidades");
    expect(addModuleSelection([], [1], [offices[0]], [])).toHaveLength(1);
    expect(() => addModuleSelection([], [], offices, [100])).toThrow("Seleccioná");
  });
  it("permite seleccionar todos los catálogos aunque generen más de 100 módulos, sin truncarlos", () => {
    const municipalities = Array.from({ length: 75 }, (_, i) => i + 1);
    const modules = addModuleSelection([], [1, 2, 3], offices, municipalities);
    expect(modules).toHaveLength(228);
    expect(modules).toContainEqual({ election_id: 3, office_id: 20, municipality_id: 75, enabled: true });
  });
});
