from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from database import users_collection
from auth import verify_token

router = APIRouter(prefix="/api/users", tags=["Users"])

security = HTTPBearer()

@router.get("/me")
async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    email = verify_token(token)

    user = await users_collection.find_one({"email": email}, {"password": 0})

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user["_id"] = str(user["_id"])
    return user


@router.put("/skin-type")
async def update_skin_type(
    data: dict,
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    token = credentials.credentials
    email = verify_token(token)

    skin_type = data.get("skinType")

    if not skin_type:
        raise HTTPException(status_code=400, detail="Skin type required")

    await users_collection.update_one(
        {"email": email},
        {"$set": {"skinType": skin_type}},
    )

    user = await users_collection.find_one({"email": email}, {"password": 0})
    user["_id"] = str(user["_id"])

    return user
