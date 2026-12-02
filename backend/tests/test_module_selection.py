from datetime import date

import pytest
from sqlalchemy import select

from tests.test_auth_rbac import client, db_session, users, headers
from app.models import Election, Office, OfficeType, Municipality, UserModule, ElectionRule
from app.schemas.invitation import InvitationInput
from app.services.invitation_service import InvitationService


@pytest.fixture
def full_catalog(db_session):
    office_type = OfficeType(code="catalog-test", name="Cargo de prueba")
    db_session.add(office_type)
    db_session.flush()
    elections = [Election(name=f"Elección {i}", election_type="interna", election_date=date(2027, 1, 1)) for i in range(2)]
    offices = [Office(code=f"cargo-{i}", name=f"Cargo {i}", office_type_id=office_type.id, scope_type="municipal" if i else "provincial",
                      municipality_based=bool(i), required_positions=1) for i in range(2)]
    municipalities = [Municipality(name=f"Localidad {i}") for i in range(75)]
    db_session.add_all([*elections, *offices, *municipalities])
    db_session.flush()
    for election in elections:
        for office in offices:
            db_session.add(ElectionRule(election_id=election.id, office_id=office.id, version=1, enabled=True, rules={}))
    db_session.commit()
    return [
        {"election_id": election.id, "office_id": office.id, "municipality_id": municipality.id if municipality else None, "enabled": True}
        for election in elections
        for office in offices
        for municipality in (municipalities if office.municipality_based else [None])
    ]


def test_save_full_catalog_and_return_all_apoderado_options(client, users, db_session, full_catalog):
    admin, apoderado = users
    body = {"username": apoderado.username, "email": apoderado.email,
            "full_name": apoderado.full_name, "is_active": True, "modules": full_catalog}
    response = client.put(f"/api/v1/users/{apoderado.id}", json=body, headers=headers(admin))
    assert response.status_code == 200, response.text
    assert len(response.json()["modules"]) == 152
    stored = list(db_session.scalars(select(UserModule).where(UserModule.user_id == apoderado.id)))
    assert len(stored) == 152
    access = headers(apoderado)
    assert len(client.get("/api/v1/auth/modules", headers=access).json()) == 152
    assert len(client.get("/api/v1/elections/", headers=access).json()) == 2
    assert len(client.get("/api/v1/offices/", headers=access).json()) == 2
    assert len(client.get("/api/v1/municipalities/", headers=access).json()) == 75
    # A rejected replacement must preserve the full saved assignment.
    response = client.put(f"/api/v1/users/{apoderado.id}", json={**body, "modules": [*full_catalog, full_catalog[0]]}, headers=headers(admin))
    assert response.status_code == 422
    assert len(client.get("/api/v1/auth/modules", headers=access).json()) == 152
    assert client.put(f"/api/v1/users/{apoderado.id}", json=body, headers=access).status_code == 403


def test_invitation_accepts_and_validates_full_catalog(db_session, full_catalog):
    payload = InvitationInput(email="full-catalog@example.com", modules=full_catalog)
    assert len(InvitationService(db_session).modules(payload.modules)) == 152
