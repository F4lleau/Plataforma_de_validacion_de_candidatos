"""Seed 2027 electoral catalogs.

Revision ID: 9b2c7e4f1a28
Revises: 1f4a9b7c2d10
Create Date: 2026-10-12 00:00:00.000000
"""

from datetime import date, datetime
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "9b2c7e4f1a28"
down_revision: Union[str, Sequence[str], None] = "1f4a9b7c2d10"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


municipalities = sa.table(
    "municipalities",
    sa.column("id", sa.Integer),
    sa.column("name", sa.String),
    sa.column("department", sa.String),
    sa.column("indec_code", sa.String),
    sa.column("population", sa.Integer),
    sa.column("electoral_category", sa.String),
    sa.column("council_titular_count", sa.Integer),
    sa.column("council_substitute_count", sa.Integer),
    sa.column("active", sa.Boolean),
)
elections = sa.table(
    "elections",
    sa.column("id", sa.Integer),
    sa.column("name", sa.String),
    sa.column("election_type", sa.String),
    sa.column("election_date", sa.Date),
    sa.column("loading_opens", sa.Date),
    sa.column("loading_closes", sa.Date),
    sa.column("active", sa.Boolean),
)
office_types = sa.table(
    "office_types",
    sa.column("id", sa.Integer),
    sa.column("code", sa.String),
)
offices = sa.table(
    "offices",
    sa.column("id", sa.Integer),
    sa.column("code", sa.String),
    sa.column("name", sa.String),
    sa.column("office_type_id", sa.Integer),
    sa.column("scope_type", sa.String),
    sa.column("municipality_based", sa.Boolean),
    sa.column("required_positions", sa.Integer),
    sa.column("requires_parity", sa.Boolean),
    sa.column("requires_alternation", sa.Boolean),
    sa.column("active", sa.Boolean),
)
election_offices = sa.table(
    "election_offices",
    sa.column("election_id", sa.Integer),
    sa.column("office_id", sa.Integer),
)
election_rules = sa.table(
    "election_rules",
    sa.column("election_id", sa.Integer),
    sa.column("office_id", sa.Integer),
    sa.column("version", sa.Integer),
    sa.column("enabled", sa.Boolean),
    sa.column("rules", sa.JSON),
    sa.column("created_at", sa.DateTime),
)


LOCALITIES = [
    ("General Jose de San Martin", "Libertador General San Martin", "220259", 31758, "primera", 9),
    ("Resistencia", "San Fernando", "220413", 291720, "primera", 11),
    ("Barranqueras", "San Fernando", "220385", 54715, "primera", 9),
    ("Charata", "Chacabuco", "220084", 30590, "primera", 9),
    ("Fontana", "San Fernando", "220399", 32027, "primera", 9),
    ("Juan Jose Castelli", "General Guemes", "220182", 33651, "primera", 9),
    ("Las Brenas", "Nueve de Julio", "220329", 28555, "primera", 9),
    ("Machagai", "Veinticinco de Mayo", "220476", 29215, "primera", 9),
    ("Presidencia Roque Saenz Pena", "Comandante Fernandez", "220077", 96944, "primera", 9),
    ("Quitilipi", "Quitilipi", "220378", 34081, "primera", 9),
    ("Villa Angela", "Mayor Luis Jorge Fontana", "220322", 44967, "primera", 9),
    ("Avia Terai", "Independencia", "220210", 7510, "segunda", 7),
    ("Campo Largo", "Independencia", "220217", 11625, "segunda", 7),
    ("Concepcion del Bermejo", "Almirante Brown", "220007", 6080, "segunda", 7),
    ("Coronel Du Graty", "Mayor Luis Jorge Fontana", "220308", 9015, "segunda", 7),
    ("Corzuela", "General Belgrano", "220133", 11988, "segunda", 7),
    ("General Pinedo", "Doce de Octubre", "220105", 17103, "segunda", 7),
    ("Hermoso Campo", "Dos de Abril", "220112", 7432, "segunda", 7),
    ("La Leonesa", "Bermejo", "220049", 10843, "segunda", 7),
    ("Las Palmas", "Bermejo", "220056", 6283, "segunda", 7),
    ("Los Frentones", "Almirante Brown", "220014", 7508, "segunda", 7),
    ("Makalle", "General Donovan", "220161", 5279, "segunda", 7),
    ("Miraflores", "General Guemes", "220189", 9141, "segunda", 7),
    ("Pampa del Indio", "Libertador General San Martin", "220287", 15287, "segunda", 7),
    ("Pampa del Infierno", "Almirante Brown", "220021", 10265, "segunda", 7),
    ("Presidencia de la Plaza", "Presidencia de la Plaza", "220357", 12499, "segunda", 7),
    ("Puerto Tirol", "Libertad", "220245", 10876, "segunda", 7),
    ("Puerto Vilelas", "San Fernando", "220406", 8878, "segunda", 7),
    ("San Bernardo", "O'Higgins", "220350", 11622, "segunda", 7),
    ("Santa Sylvina", "Fray Justo Santa Maria de Oro", "220126", 8809, "segunda", 7),
    ("Taco Pozo", "Almirante Brown", "220028", 10222, "segunda", 7),
    ("Tres Isletas", "Maipu", "220301", 25288, "segunda", 7),
    ("Villa Berthet", "San Lorenzo", "220427", 12591, "segunda", 7),
    ("Margarita Belen", "Primero de Mayo", "220371", 6512, "segunda", 7),
    ("El Sauzalito", "General Guemes", "220168", 7560, "segunda", 7),
    ("Villa Rio Bermejito", "General Guemes", "220203", 9438, "segunda", 7),
    ("La Escondida", "General Donovan", "220140", 4028, "tercera", 3),
    ("Basail", "San Fernando", "220392", 3534, "tercera", 3),
    ("Capitan Solari", "Sargento Cabral", "220434", 2337, "tercera", 3),
    ("Charadai", "Tapenaga", "220469", 2392, "tercera", 3),
    ("Chorotis", "Fray Justo Santa Maria de Oro", "220119", 3017, "tercera", 3),
    ("Ciervo Petiso", "Libertador General San Martin", "220252", 1119, "tercera", 3),
    ("Colonia Aborigen", "Veinticinco de Mayo y Quitilipi", "220473", None, "tercera", 3),
    ("Colonia Benitez", "Primero de Mayo", "220364", 3810, "tercera", 3),
    ("Colonia Elisa", "Sargento Cabral", "220441", 4882, "tercera", 3),
    ("Colonia Popular", "Libertad", "220231", 553, "tercera", 3),
    ("Colonias Unidas", "Sargento Cabral", "220448", 3954, "tercera", 3),
    ("Cote Lai", "Tapenaga", "220462", 1705, "tercera", 3),
    ("El Espinillo", "General Guemes", "220165", None, "tercera", 3),
    ("Enrique Urien", "Mayor Luis Jorge Fontana", "220315", 1098, "tercera", 3),
    ("Fuerte Esperanza", "General Guemes", "220175", 3148, "tercera", 3),
    ("Gancedo", "Doce de Octubre", "220091", 4711, "tercera", 3),
    ("General Capdevila", "Doce de Octubre", "220098", 467, "tercera", 3),
    ("General Vedia", "Bermejo", "220035", 3417, "tercera", 3),
    ("Isla del Cerrito", "Bermejo", "220042", 1900, "tercera", 3),
    ("La Clotilde", "O'Higgins", "220336", 4051, "tercera", 3),
    ("La Eduvigis", "Libertador General San Martin", "220266", 1849, "tercera", 3),
    ("La Tigra", "O'Higgins", "220343", 4458, "tercera", 3),
    ("La Verde", "General Donovan", "220154", 2952, "tercera", 3),
    ("Laguna Blanca", "Libertad", "220238", 729, "tercera", 3),
    ("Laguna Limpia", "Libertador General San Martin", "220273", 1525, "tercera", 3),
    ("Lapachito", "General Donovan", "220147", 1231, "tercera", 3),
    ("Las Garcitas", "Sargento Cabral", "220455", 4716, "tercera", 3),
    ("Mision Nueva Pompeya", "General Guemes", "220196", 4194, "tercera", 3),
    ("Napenay", "Independencia", "220224", 3276, "tercera", 3),
    ("Pampa Almiron", "Libertador General San Martin", "220280", 1758, "tercera", 3),
    ("Presidencia Roca", "Libertador General San Martin", "220294", 4895, "tercera", 3),
    ("Puerto Bermejo", "Bermejo", "220063", 1958, "tercera", 3),
    ("Puerto Eva Peron", "Bermejo", "220070", 651, "tercera", 3),
    ("Samuha", "San Lorenzo", "220420", 2111, "tercera", 3),
]

OFFICES = [
    ("gobernador-vicegobernador", "Gobernador y Vicegobernador", "provincial", False, 2, False, False),
    ("diputados-provinciales", "Diputados provinciales", "provincial", False, 32, True, True),
    ("intendentes", "Intendentes", "municipal", True, 1, False, False),
    ("concejales-primera-resistencia", "Concejales - Resistencia", "municipal", True, 22, True, True),
    ("concejales-primera-categoria", "Concejales - 1a categoria", "municipal", True, 18, True, True),
    ("concejales-segunda-categoria", "Concejales - 2a categoria", "municipal", True, 14, True, True),
    ("concejales-tercera-categoria", "Concejales - 3a categoria", "municipal", True, 6, True, True),
    ("diputados-nacionales", "Diputados nacionales", "nacional", False, 5, True, True),
    ("parlamentario-mercosur-chaco", "Parlamentario del Mercosur - Distrito Chaco", "nacional", False, 3, False, False),
]


def _positions(titular_count: int, substitute_count: int = 0, singular: str = "Cargo"):
    items = []
    position = 1
    for index in range(1, titular_count + 1):
        items.append({"position": position, "name": f"{singular} titular {index}", "group": "Titulares"})
        position += 1
    for index in range(1, substitute_count + 1):
        items.append({"position": position, "name": f"{singular} suplente {index}", "group": "Suplentes"})
        position += 1
    return items


def _rule(required_positions: int, positions: list[dict], parity: bool, alternation: bool):
    return {
        "minimum_age": 18,
        "age_reference": "unconfirmed",
        "required_positions": required_positions,
        "requires_parity": parity,
        "requires_alternation": alternation,
        "requires_affiliation": True,
        "other_requirements_confirmed": False,
        "template_is_test": True,
        "positions": positions,
    }


RULES_BY_OFFICE = {
    "gobernador-vicegobernador": _rule(
        2,
        [
            {"position": 1, "name": "Gobernador", "group": "Formula"},
            {"position": 2, "name": "Vicegobernador", "group": "Formula"},
        ],
        False,
        False,
    ),
    "diputados-provinciales": _rule(32, _positions(16, 16, "Diputado provincial"), True, True),
    "intendentes": _rule(1, [{"position": 1, "name": "Intendente", "group": "Titulares"}], False, False),
    "concejales-primera-resistencia": _rule(22, _positions(11, 11, "Concejal"), True, True),
    "concejales-primera-categoria": _rule(18, _positions(9, 9, "Concejal"), True, True),
    "concejales-segunda-categoria": _rule(14, _positions(7, 7, "Concejal"), True, True),
    "concejales-tercera-categoria": _rule(6, _positions(3, 3, "Concejal"), True, True),
    "diputados-nacionales": _rule(5, _positions(3, 2, "Diputado nacional"), False, True),
    "parlamentario-mercosur-chaco": _rule(3, _positions(1, 2, "Parlamentario Mercosur"), False, False),
}


def _get_id(bind, table, column, value):
    return bind.scalar(sa.select(table.c.id).where(column == value))


def upgrade() -> None:
    op.add_column("municipalities", sa.Column("department", sa.String(length=150), nullable=True))
    op.add_column("municipalities", sa.Column("indec_code", sa.String(length=20), nullable=True))
    op.add_column("municipalities", sa.Column("population", sa.Integer(), nullable=True))
    op.add_column("municipalities", sa.Column("electoral_category", sa.String(length=30), nullable=True))
    op.add_column("municipalities", sa.Column("council_titular_count", sa.Integer(), nullable=True))
    op.add_column("municipalities", sa.Column("council_substitute_count", sa.Integer(), nullable=True))

    bind = op.get_bind()
    for name, department, indec_code, population, category, council_count in LOCALITIES:
        values = {
            "name": name,
            "department": department,
            "indec_code": indec_code,
            "population": population,
            "electoral_category": category,
            "council_titular_count": council_count,
            "council_substitute_count": council_count,
            "active": True,
        }
        municipality_id = _get_id(bind, municipalities, municipalities.c.name, name)
        if municipality_id:
            bind.execute(
                municipalities.update()
                .where(municipalities.c.id == municipality_id)
                .values(**values)
            )
        else:
            bind.execute(municipalities.insert().values(**values))

    election_id = _get_id(bind, elections, elections.c.name, "Internas abiertas 2027")
    if not election_id:
        result = bind.execute(
            elections.insert()
            .values(
                name="Internas abiertas 2027",
                election_type="interna",
                election_date=date(2027, 6, 20),
                loading_opens=date(2027, 5, 10),
                loading_closes=date(2027, 6, 20),
                active=True,
            )
            .returning(elections.c.id)
        )
        election_id = result.scalar_one()

    office_type_id = _get_id(bind, office_types, office_types.c.code, "electivo")
    office_ids = {}
    for code, name, scope_type, municipality_based, required, parity, alternation in OFFICES:
        office_id = _get_id(bind, offices, offices.c.code, code)
        values = {
            "code": code,
            "name": name,
            "office_type_id": office_type_id,
            "scope_type": scope_type,
            "municipality_based": municipality_based,
            "required_positions": required,
            "requires_parity": parity,
            "requires_alternation": alternation,
            "active": True,
        }
        if office_id:
            bind.execute(offices.update().where(offices.c.id == office_id).values(**values))
        else:
            result = bind.execute(offices.insert().values(**values).returning(offices.c.id))
            office_id = result.scalar_one()
        office_ids[code] = office_id
        existing_link = bind.scalar(
            sa.select(election_offices.c.office_id).where(
                election_offices.c.election_id == election_id,
                election_offices.c.office_id == office_id,
            )
        )
        if not existing_link:
            bind.execute(
                election_offices.insert().values(
                    election_id=election_id,
                    office_id=office_id,
                )
            )
        existing_rule = bind.scalar(
            sa.select(election_rules.c.office_id).where(
                election_rules.c.election_id == election_id,
                election_rules.c.office_id == office_id,
                election_rules.c.version == 1,
            )
        )
        if not existing_rule:
            bind.execute(
                election_rules.insert().values(
                    election_id=election_id,
                    office_id=office_id,
                    version=1,
                    enabled=True,
                    rules=RULES_BY_OFFICE[code],
                    created_at=datetime.utcnow(),
                )
            )


def downgrade() -> None:
    bind = op.get_bind()
    election_id = _get_id(bind, elections, elections.c.name, "Internas abiertas 2027")
    office_ids = [
        _get_id(bind, offices, offices.c.code, code)
        for code, *_ in OFFICES
    ]
    office_ids = [value for value in office_ids if value]
    if election_id and office_ids:
        bind.execute(
            election_rules.delete().where(
                election_rules.c.election_id == election_id,
                election_rules.c.office_id.in_(office_ids),
            )
        )
        bind.execute(
            election_offices.delete().where(
                election_offices.c.election_id == election_id,
                election_offices.c.office_id.in_(office_ids),
            )
        )
    for office_id in office_ids:
        bind.execute(offices.delete().where(offices.c.id == office_id))
    if election_id:
        bind.execute(elections.delete().where(elections.c.id == election_id))

    op.drop_column("municipalities", "council_substitute_count")
    op.drop_column("municipalities", "council_titular_count")
    op.drop_column("municipalities", "electoral_category")
    op.drop_column("municipalities", "population")
    op.drop_column("municipalities", "indec_code")
    op.drop_column("municipalities", "department")
