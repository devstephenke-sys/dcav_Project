from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(title='ZohoClone API - Phase1 Day1')

origins = [
    "http://localhost:5173",
    "http://localhost:3000",
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "ZohoClone API - Phase1 Day1. Visit /api/v1/health for health check."}

@app.get("/api/v1/health")
def health_check():
    return {"status": "ok"}
