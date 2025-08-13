import uuid
from datetime import datetime

from sqlalchemy import Column, String, Boolean, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID, ARRAY
from sqlalchemy.orm import relationship

from core.database import Base
from utilities.ModelMixins import TimeStampsMixins


class RoleGroup(Base, TimeStampsMixins):
    __tablename__ = "role_group"
    group_name = Column(String(50), nullable=False)
    group_code = Column(String(50), nullable=False)
    visible = Column(Boolean, default=True)

    users = relationship("Users", back_populates="user_roles")


class Users(Base, TimeStampsMixins):
    __tablename__ = "users"
    username = Column(String(150), unique=True, nullable=False)
    email = Column(String(254), unique=True, nullable=True)
    password = Column(String(255), nullable=False)  # hashed password
    first_name = Column(String(150), nullable=True)
    last_name = Column(String(150), nullable=True)
    last_login = Column(DateTime, nullable=True)
    keycloak_uuid = Column(String(136), nullable=False)
    is_owner = Column(Boolean, default=False)
    user_roles_id = Column(UUID(as_uuid=True), ForeignKey("role_group.id"), nullable=True)
    user_roles = relationship("RoleGroup", back_populates="users")
    application_roles = Column(ARRAY(String(50)), default=[])
    is_delete = Column(Boolean, default=False)
    status = Column(Boolean, default=True)
