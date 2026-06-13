from fastapi import Depends, FastAPI
from fastapi.security import OAuth2AuthorizationCodeBearer
from fief_client import FiefAccessTokenInfo, FiefAsync
from fief_client.integrations.fastapi import FiefAuth

fief = FiefAsync(
    "http://localhost:8001",
    "oxAxngthVlXSCN0NvmOjyP3mTbllDnL34JcAjQoi05k",
    "9QQa1_OpaXfpb7ED_Y3Sipyh8KCNA2v4CNEt1knNUgA",
)

scheme = OAuth2AuthorizationCodeBearer(
    "http://localhost:8001/authorize",
    "http://localhost:8001/api/token",
    scopes={"openid": "openid", "offline_access": "offline_access"},
    auto_error=False,
)

auth = FiefAuth(fief, scheme)

app = FastAPI()


@app.get("/user")
async def get_user(
    access_token_info: FiefAccessTokenInfo = Depends(auth.authenticated()),
):
    return access_token_info
