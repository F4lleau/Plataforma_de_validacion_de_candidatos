# Estado - Task 24

## Estado actual

Implementada localmente y migrada en Neon.

## Cambios realizados

- Se agrego metadata electoral a `municipalities`: departamento, codigo INDEC, poblacion, categoria electoral y cupos de concejales titulares/suplentes.
- Se creo la migracion `9b2c7e4f1a28_seed_2027_electoral_catalogs.py`.
- La migracion carga:
  - proceso `Internas abiertas 2027`;
  - 70 localidades del Chaco;
  - cargos provinciales y nacionales indicados en el informe;
  - reglas base de composicion para las plantillas actuales.
- La UI de localidades muestra departamento, categoria, poblacion y cupos de concejales.
- Se agrego una prueba de contrato para crear/listar localidades con metadata.
- Se aplico Alembic hasta `9b2c7e4f1a28` en la base Neon configurada.
- Verificacion de lectura: 70 localidades; categorias `primera=11`, `segunda=25`, `tercera=34`; 9 cargos 2027.

## Decisiones y observaciones

- El informe habla de 11 municipios de 1a, 25 de 2a y 34 de 3a categoria.
- El PDF de municipios extrae 70 gobiernos locales, pero contiene diferencias entre categoria historica/legal y poblacion 2010. Para que los totales de concejales cierren con el informe, la migracion guarda una categoria electoral operativa y documenta que debe validarse institucionalmente.
- El caso Resistencia se separa porque supera 100.000 habitantes y tiene 11 concejales; el resto de 1a categoria usa 9.
- Las reglas quedan como plantillas de prueba hasta confirmar requisitos legales definitivos.

## Pendientes

- Confirmar si la fecha de carga de candidatos se cierra en la interna tentativa o si debe modelarse otra fecha administrativa posterior.
- Definir si el sistema debe bloquear automaticamente cargo/localidad incompatible al asignar apoderados o crear listas.
