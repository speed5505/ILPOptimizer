from fastapi import FastAPI
from backend.api.testapi import router as testapi_router
from backend.api.build import router as build_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://localhost:3000",
    "http://localhost:5173"  # Vite development server
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(testapi_router)
app.include_router(build_router)