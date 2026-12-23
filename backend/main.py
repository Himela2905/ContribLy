from fastapi import FastAPI, HTTPException
from database import engine, Base
import models
from sqlalchemy import text
from database import SessionLocal
import os
from dotenv import load_dotenv
from urllib.parse import urlencode
from fastapi.responses import RedirectResponse
import requests

load_dotenv()

GITHUB_CLIENT_ID = os.getenv("GITHUB_CLIENT_ID")
GITHUB_CLIENT_SECRET = os.getenv("GITHUB_CLIENT_SECRET")
GITHUB_REDIRECT_URI = os.getenv("GITHUB_REDIRECT_URI")

app=FastAPI()

#Base.metadata.create_all(bind=engine)

@app.get("/health")
def health():
    return {"Status" : "OK"}

@app.get("/db-check")
def db_check():
    with SessionLocal() as session:
        session.execute(text("SELECT 1"))
    return {"db": "ok"}

@app.get("/auth/login")
def login():
    params = {
        "client_id": GITHUB_CLIENT_ID,
        "redirect_uri": GITHUB_REDIRECT_URI,
        "scope": "read:user",
    }
    url = "https://github.com/login/oauth/authorize?" + urlencode(params)
    return RedirectResponse(url)


@app.get("/auth/callback")
def callback(code: str):
    token_response = requests.post(
        "https://github.com/login/oauth/access_token",
        data={
            "client_id": GITHUB_CLIENT_ID,
            "client_secret": GITHUB_CLIENT_SECRET,
            "code": code,
        },
        headers={"Accept": "application/json"},
        timeout=10,
    )
    access_token = token_response.json().get("access_token")
    if not access_token:
        raise HTTPException(status_code=400, detail="GitHub login failed. Please try again.")

    user_response = requests.get(
        "https://api.github.com/user",
        headers={
            "Authorization": f"Bearer {access_token}",
            "Accept": "application/vnd.github+json",
        },
        timeout=10,
    )
    if user_response.status_code != 200:
        raise HTTPException(status_code=502, detail="Could not fetch your GitHub profile.")

    github_user = user_response.json()
    return {
        "github_id": github_user["id"],
        "username": github_user["login"],
        "avatar_url": github_user["avatar_url"],
    }