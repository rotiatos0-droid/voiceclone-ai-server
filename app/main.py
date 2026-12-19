
import os
from typing import Optional

from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="VoiceClone AI Server")

ACCESS_KEY = os.getenv("APP_ACCESS_KEY", "")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def check_key(key):
    if ACCESS_KEY and key != ACCESS_KEY:
        raise HTTPException(status_code=401, detail="Access key salah")

@app.get("/")
def home():
    return {"status": "online", "server": "VoiceClone AI"}

@app.get("/api/health")
def health(x_access_key: Optional[str] = Header(None)):
    check_key(x_access_key)
    return {
        "ok": True,
        "providerConfigured": False,
        "message": "Server aktif, AI belum dipasang"
    }

@app.get("/api/voices")
def voices(x_access_key: Optional[str] = Header(None)):
    check_key(x_access_key)
    return {"voices": []}

@app.post("/api/tts")
def tts(x_access_key: Optional[str] = Header(None)):
    check_key(x_access_key)
    raise HTTPException(
        status_code=503,
        detail="Mesin TTS belum dikonfigurasi"
    )

@app.post("/api/voices")
def create_voice(x_access_key: Optional[str] = Header(None)):
    check_key(x_access_key)
    raise HTTPException(
        status_code=503,
        detail="Mesin voice cloning belum dikonfigurasi"
    )

@app.delete("/api/voices/{voice_id}")
def delete_voice(
    voice_id: str,
    x_access_key: Optional[str] = Header(None)
):
    check_key(x_access_key)
    raise HTTPException(
        status_code=503,
        detail="Mesin voice cloning belum dikonfigurasi"
    )
