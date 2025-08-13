from datetime import datetime
from jose import jwt, JWTError
from fastapi import Depends, HTTPException, status
import requests

from project.core.config import OIDC_HOST, OIDC_REALM, OIDC_RP_IDP_SIGN_KEY, OIDC_AUDIENCE


class SSOHandler:
    def __init__(self):
        self.access_token = None

    def verify_claims(self, claims):
        if "status" in claims:
            raise HTTPException(status_code=401, detail=claims.get("message", "Invalid claims"))
        return "preferred_username" in claims

    def create_user(self, claims):
        return {
            "username": claims.get("preferred_username"),
            "email": claims.get("email"),
            "first_name": claims.get("given_name"),
            "last_name": claims.get("family_name"),
            "keycloak_uuid": claims.get("sub"),
            "roles": self.get_roles(claims),
            "last_login": datetime.utcnow(),
        }

    def update_user(self, user, claims):
        user["last_login"] = datetime.utcnow()
        user["roles"] = self.get_roles(claims)
        return user

    def verify(self, access_token: str):
        try:
            claim = jwt.decode(
                access_token,
                OIDC_RP_IDP_SIGN_KEY,
                audience=OIDC_AUDIENCE,
                algorithms=["RS256"],
                issuer=f"{OIDC_HOST}/realms/{OIDC_REALM}",
            )
            return claim
        except JWTError as e:
            raise HTTPException(status_code=401, detail=str(e))

    def get_roles(self, claim):
        resource_access = claim.get("resource_access", {})
        onboard_access = resource_access.get("onboard", {})
        roles = onboard_access.get("roles", [])
        return [role for role in roles if role.startswith("CAN")]


def get_current_user(token: str, handler: SSOHandler = Depends(SSOHandler)):
    if not token.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid token format")
    access_token = token.split(" ")[1]

    claims = handler.verify(access_token)
    if not handler.verify_claims(claims):
        raise HTTPException(status_code=401, detail="Claims verification failed")

    user = handler.create_user(claims)
    return user
