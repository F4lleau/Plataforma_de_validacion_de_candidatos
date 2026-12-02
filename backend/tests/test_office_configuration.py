from datetime import date, timedelta

from sqlalchemy import select

from tests.test_auth_rbac import client, db_session, users, headers
from tests.test_module_selection import full_catalog
from app.models import Office, Election, ElectionRule, ElectoralList


def test_legacy_scope_edit_and_rule_setup_unblock_list_creation(client, users, db_session, full_catalog):
    admin, apoderado = users
    module = next(m for m in full_catalog if m["municipality_id"] is not None)
    office = db_session.get(Office, module["office_id"])
    office.scope_type = "Municipal"
    election = db_session.get(Election, module["election_id"])
    election.loading_opens = date.today() - timedelta(days=1)
    election.loading_closes = date.today() + timedelta(days=1)
    election.election_date = date.today() + timedelta(days=10)
    for rule in db_session.scalars(select(ElectionRule).where(ElectionRule.election_id == election.id, ElectionRule.office_id == office.id)):
        db_session.delete(rule)
    db_session.commit()
    body = dict(name=office.name, election_id=election.id, office_type_id=office.office_type_id,
                scope_type="municipal", municipality_based=True, required_positions=1,
                requires_parity=False, requires_alternation=False, active=True)
    response = client.put(f"/api/v1/offices/{office.id}", json=body, headers=headers(admin))
    assert response.status_code == 200, response.text
    assert response.json()["scope_type"] == "municipal"
    assert client.put(f"/api/v1/offices/{office.id}", json={**body, "scope_type": "provincial"}, headers=headers(admin)).status_code == 409
    assert client.put(f"/api/v1/offices/{office.id}", json={**body, "municipality_based": False}, headers=headers(admin)).status_code == 409
    response = client.put(f"/api/v1/users/{apoderado.id}", headers=headers(admin), json={
        "username": apoderado.username, "email": apoderado.email, "full_name": apoderado.full_name, "modules": [module],
    })
    assert response.status_code == 200
    list_body = {k: v for k, v in module.items() if k != "enabled"}
    list_body.update(list_name="Lista de prueba", list_number="TEST-1")
    response = client.post("/api/v1/lists/", json=list_body, headers=headers(apoderado))
    assert response.status_code == 409
    assert "Configurar reglas" in response.json()["detail"]
    rules = dict(enabled=True, minimum_age=18, age_reference="unconfirmed", required_positions=1,
                 requires_parity=False, requires_alternation=False, requires_affiliation=True,
                 other_requirements_confirmed=False, template_is_test=True,
                 positions=[dict(position=1, name="Intendente", group="Titulares")])
    path = f"/api/v1/elections/{election.id}/rules/{office.id}"
    assert client.post(path, json=rules, headers=headers(apoderado)).status_code == 403
    response = client.post(path, json=rules, headers=headers(admin))
    assert response.status_code == 201, response.text
    original_rule_id = response.json()["id"]
    response = client.post("/api/v1/lists/", json=list_body, headers=headers(apoderado))
    assert response.status_code == 201, response.text
    list_id = response.json()["id"]
    response = client.post(path, json={**rules, "minimum_age": 21}, headers=headers(admin))
    assert response.status_code == 201
    assert response.json()["version"] == 2
    assert db_session.get(ElectoralList, list_id).rule_version_id == original_rule_id
