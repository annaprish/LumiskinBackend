# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.auth_routes import router as auth_router
from database import ping_db
from fastapi import APIRouter
from routes.user_routes import router as user_router

import uvicorn

app = FastAPI(title="LumiSkin API", version="1.0.0")

# CORS configuration for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router)
app.include_router(user_router)


router = APIRouter(prefix="/api/auth")

@app.on_event("startup")
async def startup_event():
    await ping_db()

@app.get("/")
async def root():
    return {"message": "LumiSkin API is running"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
