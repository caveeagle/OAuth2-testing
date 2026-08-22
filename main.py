import os

from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from authlib.integrations.starlette_client import OAuth

#######################################################

DEBUG = 1

#######################################################

load_dotenv()

app = FastAPI()

app.mount('/static', StaticFiles(directory='static'), name='static')

templates = Jinja2Templates(directory="templates")

app.add_middleware(SessionMiddleware, secret_key=os.getenv("SECRET_KEY"))

oauth = OAuth()
oauth.register(
    name="google",
    client_id=os.getenv("GOOGLE_CLIENT_ID"),
    client_secret=os.getenv("GOOGLE_CLIENT_SECRET"),
    server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
    client_kwargs={"scope": "openid email profile"},
)


@app.get("/")
def home(request: Request):
    user = request.session.get("user")
    if user:
        return RedirectResponse(url="/profile")
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/login")
async def login(request: Request):
    redirect_uri = request.url_for("auth_callback")
    return await oauth.google.authorize_redirect(request, redirect_uri)


@app.get("/auth/callback")
async def auth_callback(request: Request):
    token = await oauth.google.authorize_access_token(request)
    user_info = token.get("userinfo")
    
    if(DEBUG):
        print(user_info)
    
    request.session["user"] = dict(user_info)
    return RedirectResponse(url="/profile")


MASTER_MAIL = os.getenv("MASTER_MAIL")

@app.get("/profile")
def profile(request: Request):
    user = request.session.get("user")
    if not user:
        return RedirectResponse(url="/login")

    if(DEBUG):
        print(user)
                
    is_master = (user.get("email") == MASTER_MAIL)

    return templates.TemplateResponse(
        "profile.html",
        {"request": request, "user": user, "is_master": is_master}
    )


@app.get("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/")    
       
    