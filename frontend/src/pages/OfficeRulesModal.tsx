import { useState } from "react";
import { useFieldArray, useForm } from "react-hook-form";
import { Field, Feedback } from "../components/forms/FormUI";
import { ActionButton, Modal } from "../components/ui/ActionUI";
import { useRemote } from "../hooks/useRemote";
import { save, type Election, type Office, type Rules, type RuleVersion } from "../services/management.service";

function RulesEditor({ office, electionId, current, onSaved }: {
  office: Office; electionId: number; current?: RuleVersion; onSaved: () => void;
}) {
  const form = useForm<Rules & { enabled: boolean }>({ defaultValues: {
    minimum_age: 18, age_reference: "unconfirmed", required_positions: office.required_positions,
    requires_parity: office.requires_parity, requires_alternation: office.requires_alternation,
    requires_affiliation: true, other_requirements_confirmed: false, template_is_test: true,
    ...current?.rules, enabled: current?.enabled ?? true,
    positions: current?.rules.positions ?? Array.from({ length: office.required_positions }, (_, i) => ({
      position: i + 1, name: `Lugar ${i + 1}`, group: "Titulares",
    })),
  } });
  const positions = useFieldArray({ control: form.control, name: "positions" });
  const [error, setError] = useState("");
  return <form className="space-y-4" onSubmit={form.handleSubmit(async (values) => {
    try {
      await save(`/elections/${electionId}/rules/${office.id}`, values);
      onSaved();
    } catch (error) { setError((error as Error).message); }
  })}>
    <p className="text-sm text-muted-foreground">{current ? `Versión actual: ${current.version}. Los cambios crean una nueva versión; las listas existentes conservan sus reglas.` : "Sin reglas configuradas. Completá la plantilla para habilitar la creación de listas."}</p>
    {!current && <p className="text-sm text-muted-foreground">Los valores iniciales son de prueba. Revisá edades, composición y requisitos antes de confirmar reglas definitivas.</p>}
    <Feedback error={error} />
    <div className="grid gap-3 sm:grid-cols-2">
      <Field label="Edad mínima"><input type="number" className="field" min={18} max={100} required {...form.register("minimum_age", { valueAsNumber: true })} /></Field>
      <Field label="Fecha de referencia para edad"><select className="field" {...form.register("age_reference")}>
        <option value="unconfirmed">Pendiente de confirmar</option><option value="election_date">Fecha electoral</option><option value="loading_closes">Cierre de carga</option>
      </select></Field>
      <Field label="Cantidad de lugares"><input type="number" className="field" min={1} max={200} required {...form.register("required_positions", { valueAsNumber: true })} /></Field>
    </div>
    <div className="grid gap-2 text-sm sm:grid-cols-2">
      {([
        ["enabled", "Reglas habilitadas para crear listas"], ["requires_parity", "Requiere paridad 50/50 (cantidad par)"],
        ["requires_alternation", "Requiere alternancia"], ["requires_affiliation", "Validar afiliación"],
        ["template_is_test", "Plantilla de prueba"], ["other_requirements_confirmed", "Otros requisitos confirmados"],
      ] as const).map(([name, label]) => <label key={name} className="flex items-start gap-2"><input type="checkbox" className="mt-1" {...form.register(name)} />{label}</label>)}
    </div>
    <ActionButton type="button" variant="secondary" onClick={() => {
      const count = form.getValues("required_positions");
      if (!Number.isInteger(count) || count < 1 || count > 200) { setError("Indicá entre 1 y 200 lugares."); return; }
      const previous = form.getValues("positions");
      positions.replace(Array.from({ length: count }, (_, i) => previous[i] ?? { position: i + 1, name: `Lugar ${i + 1}`, group: "Titulares" }));
      setError("");
    }}>Ajustar plantilla a cantidad de lugares</ActionButton>
    <div className="max-h-64 overflow-auto rounded-lg border">
      <table className="data-table"><thead><tr><th>Lugar</th><th>Nombre</th><th>Grupo (titulares/suplentes)</th></tr></thead><tbody>
        {positions.fields.map((position, i) => <tr key={position.id}>
          <td>{position.position}</td>
          <td><input aria-label={`Nombre del lugar ${i + 1}`} className="field" required maxLength={150} {...form.register(`positions.${i}.name`)} /></td>
          <td><input aria-label={`Grupo del lugar ${i + 1}`} className="field" required maxLength={100} {...form.register(`positions.${i}.group`)} /></td>
        </tr>)}
      </tbody></table>
    </div>
    <ActionButton disabled={form.formState.isSubmitting}>Guardar reglas</ActionButton>
  </form>;
}

export default function OfficeRulesModal({ office, elections, onClose, changed }: {
  office: Office; elections: Election[]; onClose: () => void; changed: () => void;
}) {
  const [electionId, setElectionId] = useState(office.election_ids?.[0] ?? elections[0]?.id ?? 0);
  const versions = useRemote<RuleVersion[]>(electionId ? `/elections/${electionId}/rules` : "");
  const current = versions.data?.filter((rule) => rule.office_id === office.id).sort((a, b) => b.version - a.version)[0];
  return <Modal title={`Configurar reglas · ${office.name}`} onClose={onClose}>
    <div className="space-y-4">
      <Field label="Proceso electoral"><select className="field" value={electionId} onChange={(event) => setElectionId(Number(event.target.value))}>
        <option value={0}>Seleccionar proceso</option>
        {elections.map((election) => <option key={election.id} value={election.id}>{election.name}</option>)}
      </select></Field>
      <Feedback error={versions.error} />
      {electionId > 0 && versions.loading && <p role="status">Cargando reglas...</p>}
      {electionId > 0 && !versions.loading && !versions.error && <RulesEditor key={`${electionId}-${current?.id ?? "new"}`} office={office} electionId={electionId} current={current} onSaved={() => { changed(); onClose(); }} />}
    </div>
  </Modal>;
}
