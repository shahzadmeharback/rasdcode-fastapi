import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = (f"postgresql://{os.getenv("POSTGRES_DB_USER")}:{os.getenv("POSTGRES_DB_PASSWORD")}"
                f"@{os.getenv("POSTGRES_DB_HOST")}:{os.getenv("POSTGRES_DB_PORT")}/{os.getenv("POSTGRES_DB_NAME")}")


OIDC_AUDIENCE = os.getenv("OIDC_AUDIENCE", "account")
OIDC_HOST = os.getenv("OIDC_HOST", "https://accounts.einvotca.com")
OIDC_REALM = os.getenv("OIDC_REALM", "rasd-code")
OIDC_RP_CLIENT_ID = os.getenv("OIDC_RP_CLIENT_ID", "backend")
OIDC_RP_CLIENT_SECRET = os.getenv("OIDC_RP_CLIENT_SECRET", "uMqY0flV1ScUq7t659HlH5ltfM8UmbUZ")

OIDC_OP_AUTHORIZATION_ENDPOINT = f"{OIDC_HOST}/realms/{OIDC_REALM}/protocol/openid-connect/auth"
OIDC_OP_TOKEN_ENDPOINT = f"{OIDC_HOST}/realms/{OIDC_REALM}/protocol/openid-connect/token"
OIDC_OP_USER_ENDPOINT = f"{OIDC_HOST}/realms/{OIDC_REALM}/protocol/openid-connect/userinfo"

TOKEN_EXPIRATION_TIME = int(os.getenv("TOKEN_EXPIRATION_TIME", 300))
TOKEN_VERIFY_EXPIRATION = True
TOKEN_VERIFY_SIGNATURE = True
TOKEN_EXPIRATION_LEEWAY = int(os.getenv("TOKEN_EXPIRATION_LEEWAY", 60))

OIDC_OP_JWKS_ENDPOINT = f"{OIDC_HOST}/realms/{OIDC_REALM}/protocol/openid-connect/certs"
OIDC_RP_SIGN_ALGO = os.getenv("OIDC_RP_SIGN_ALGO", "RS256")
OIDC_RP_IDP_SIGN_KEY = """-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAsO0ESrqPM
M+fAfUS+lXgGQ1OGJmMv9v4FYkMlP0hxPbYAIqIILhCbrWA8jAnDagj
T70AH8hDQ3A7RCjBy9j1NenA3Ui2jWjMXXJz0iT0loTIzu9CvrbikOtj3Z
W8QG0jGFu9c1EjcIVtQz83ODUD+q/L/J7ha2qtzShzWF4Aemdo2qMS
Mj5kTX0mH2RCfK4S1VwaUlkUO7atC3e8J+cwX8094gzhgoFHfrHTbc
C8Njirh6TJQoA10gq0e8PFASwzOIrv0ACfzAugk+roKaoP0yX/Vzr+/dIay
1wDcb2aMQNNizrGXQ1DsD2cgMjIymvNO5tSQNQMwKjXW5fb2Oul1QI
DAQAB
-----END PUBLIC KEY-----"""

OIDC_CALLBACK_REDIRECT_URI = os.getenv("OIDC_CALLBACK_REDIRECT_URI", "http://localhost:8000/api/callback/")
OIDC_RP_SCOPES = os.getenv("OIDC_RP_SCOPES", "roles email profile")
OIDC_VERIFY_SSL = os.getenv("OIDC_VERIFY_SSL", "False").lower() in ("true", "1", "yes")
OIDC_CREATE_USER = os.getenv("OIDC_CREATE_USER", "True").lower() in ("true", "1", "yes")