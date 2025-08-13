from typing import List

import requests
from fastapi import APIRouter, HTTPException, Depends

from accounts.schemas import KeycloakRefreshRequest, TokenResponse, KeycloakTokenRequest, GetUserResponse, \
    CreateUserSchema, GetRolesGroupsResponse, CreateRoleGroupsResponse
from core.config import OIDC_RP_CLIENT_ID, OIDC_RP_CLIENT_SECRET, OIDC_OP_TOKEN_ENDPOINT
from sqlalchemy.orm import Session

from accounts.models import Users, RoleGroup
from core.database import get_db

from accounts.keycloak import create_user

router = APIRouter(prefix="/accounts", tags=["Users"])


@router.post("/auth/", response_model=TokenResponse)
def get_keycloak_token(body: KeycloakTokenRequest):
    data = {
        "grant_type": "password",
        "client_id": OIDC_RP_CLIENT_ID,
        "username": body.username,
        "password": body.password,
        "client_secret": OIDC_RP_CLIENT_SECRET,
    }

    response = requests.post(OIDC_OP_TOKEN_ENDPOINT, data=data)
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail=response.json())

    json_data = response.json()
    token = json_data.get("access_token")
    refresh = json_data.get("refresh_token")

    if not token:
        raise HTTPException(status_code=400, detail="No access token returned")

    return {"token": f"Bearer {token}", "refresh_token": refresh}


@router.post("/refresh-token/", response_model=TokenResponse)
def get_keycloak_refresh_token(body: KeycloakRefreshRequest):
    data = {
        "grant_type": "refresh_token",
        "client_id": OIDC_RP_CLIENT_ID,
        "refresh_token": body.refresh_token,
        "client_secret": OIDC_RP_CLIENT_SECRET,
    }

    response = requests.post(OIDC_OP_TOKEN_ENDPOINT, data=data)
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail=response.json())

    json_data = response.json()
    token = json_data.get("access_token")
    refresh = json_data.get("refresh_token")

    if not token:
        raise HTTPException(status_code=400, detail="No access token returned")

    return {"token": f"Bearer {token}", "refresh_token": refresh}


@router.get("/user/", response_model=List[GetUserResponse])
async def get_user(db: Session = Depends(get_db)):
    return db.query(Users).filter(Users.is_delete == False).all()


@router.post("user/")
async def user_create(request: CreateUserSchema, db: Session = Depends(get_db)):
    user = Users(**request.dict())
    await create_user(db, user)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.get("/user/{pk}/", response_model=GetUserResponse)
async def get_user(pk: str, db: Session = Depends(get_db)):
    user = db.query(Users).filter(Users.id == pk).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.put("/user/{pk}/")
async def update_user(pk: str, request: CreateUserSchema, db: Session = Depends(get_db)):
    user = db.query(Users).filter(Users.id == pk).update(request.dict())
    return user


@router.delete("/user/{pk}/")
async def delete_user(pk: str, db: Session = Depends(get_db)):
    user = db.query(Users).filter(Users.id == pk).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    return {"message": "User deleted"}


@router.get("/role-group/", response_model=List[GetRolesGroupsResponse])
async def get_roles_groups(db: Session = Depends(get_db)):
    return db.query(RoleGroup).all()

@router.post("/role-group/", response_model=GetRolesGroupsResponse)
async def create_role_group(request: CreateRoleGroupsResponse, db: Session = Depends(get_db)):
    group = RoleGroup(**request.dict())
    db.add(group)
    db.commit()
    db.refresh(group)
    return group
