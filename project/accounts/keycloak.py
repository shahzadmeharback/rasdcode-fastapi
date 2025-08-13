import json
import requests

from sqlalchemy.orm import Session
from accounts.models import RoleGroup
from core.config import OIDC_HOST, OIDC_REALM

base = OIDC_HOST
realm = OIDC_REALM


def create_user(db: Session, token, **data):
    url = f"{base}/admin/realms/{realm}/users"
    payload = json.dumps({
        "username": data["username"],
        "email": data["email"],
        "firstName": data["first_name"],
        "lastName": data["last_name"],
        "enabled": True,
        "emailVerified": False,
        "credentials": [
            {"type": "password", "value": data["password"], "temporary": False}
        ]
    })
    headers = {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer ' + str(token)
    }
    response = requests.post(url, headers=headers, data=payload)

    if response.status_code == 201:
        user_id = get_user_id(token, data["username"])
        user_code = user_id.json()[0]['id']

        if data.get("user_roles"):
            assigned_role = db.query(RoleGroup).filter(RoleGroup.id == data["user_roles"].id).first().group_code
            remove_role_setup = get_role_group_by_name(db, "Setup").group_code
            remove_role_owner = get_role_group_by_name(db, "Owner").group_code
            add_user_to_group(token, user_code, assigned_role)
            remove_user_from_group(token, user_code, remove_role_setup)
            remove_user_from_group(token, user_code, remove_role_owner)

        return response, user_code
    else:
        return response, None


def get_role_group_by_name(db: Session, name: str):
    return db.query(RoleGroup).filter(RoleGroup.group_name == name).first()


def get_user_id(token, username):
    url = f"{base}/admin/realms/{realm}/users?username={username}"
    headers = {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer ' + str(token)
    }
    return requests.get(url, headers=headers)


def add_user_to_group(token, user_id, group_id):
    url = f"{base}/admin/realms/{realm}/users/{user_id}/groups/{group_id}"
    headers = {'Authorization': f'Bearer {token}'}
    return requests.put(url.strip(), headers=headers)


def remove_user_from_group(token, user_id, group_id):
    url = f"{base}/admin/realms/{realm}/users/{user_id}/groups/{group_id}"
    headers = {'Authorization': f'Bearer {token}'}
    return requests.delete(url, headers=headers)
