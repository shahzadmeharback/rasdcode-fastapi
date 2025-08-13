from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class KeycloakTokenRequest(BaseModel):
    username: str
    password: str


class KeycloakRefreshRequest(BaseModel):
    refresh_token: str


class TokenResponse(BaseModel):
    token: str
    refresh_token: str


class RoleGroupResponse(BaseModel):
    id: UUID
    group_name: str

    class Config:
        orm_mode = True

class GetUserResponse(BaseModel):
    id: UUID
    username: str
    email: Optional[str]
    first_name: Optional[str]
    last_name: Optional[str]
    status: bool
    user_roles: Optional[RoleGroupResponse]

    class Config:
        orm_mode = True


class CreateUserSchema(BaseModel):
    username: str
    email: str
    first_name: str
    last_name: str
    password: str
    user_roles_id: UUID


class GetRolesGroupsResponse(BaseModel):
    id: UUID
    group_name: str
    group_code: str

class CreateRoleGroupsResponse(BaseModel):
    group_name: str
    group_code: str
    visible: bool

    class Config:
        orm_mode = True
