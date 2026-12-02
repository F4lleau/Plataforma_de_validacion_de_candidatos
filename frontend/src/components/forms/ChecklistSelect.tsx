import { useId } from "react";

export default function ChecklistSelect({ label, options, value, onChange, disabled = false }: {
  label: string;
  options: { id: number; name: string }[];
  value: number[];
  onChange: (value: number[]) => void;
  disabled?: boolean;
}) {
  const id = useId();
  const selected = options.filter((option) => value.includes(option.id));
  return (
    <div className="min-w-0 space-y-1">
      <span id={id} className="text-xs text-muted-foreground">{label}</span>
      <details className="relative" onKeyDown={(event) => {
        if (event.key === "Escape" && event.currentTarget.open) {
          event.stopPropagation();
          event.currentTarget.open = false;
          event.currentTarget.querySelector("summary")?.focus();
        }
      }}>
        <summary className={`field cursor-pointer ${disabled ? "pointer-events-none opacity-50" : ""}`}
          aria-labelledby={id} aria-disabled={disabled}>
          {selected.length === 0 ? "Seleccionar" : selected.length === 1
            ? selected[0].name : `${selected.length} seleccionados`}
        </summary>
        {!disabled && (
          <div className="absolute left-0 top-full z-20 mt-1 w-full min-w-52 rounded-lg border bg-white p-2 shadow-lg">
            <div className="mb-2 flex gap-3 border-b pb-2">
              <button type="button" className="text-sm underline" onClick={() => onChange(options.map((o) => o.id))}>Todos</button>
              <button type="button" className="text-sm underline" onClick={() => onChange([])}>Limpiar</button>
            </div>
            <div className="max-h-52 overflow-auto">
              {options.map((option) => (
                <label key={option.id} className="flex cursor-pointer items-start gap-2 rounded p-2 text-sm hover:bg-muted">
                  <input type="checkbox" className="mt-1" checked={value.includes(option.id)}
                    onChange={(event) => onChange(event.target.checked
                      ? [...value, option.id] : value.filter((item) => item !== option.id))} />
                  {option.name}
                </label>
              ))}
              {!options.length && <p className="p-2 text-sm">No hay opciones disponibles.</p>}
            </div>
          </div>
        )}
      </details>
    </div>
  );
}
