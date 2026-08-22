# Google OAuth2 testing

A small FastAPI web application for testing Google OAuth 2.0 / OpenID Connect authentication.

The application demonstrates the complete flow:
- Sign in with Google
- Retrieve userinfo
- Store the user in a session
- Display the profile
- Special greeting for the “master” (if the email matches `MASTER_MAIL`)
- Sign out

## Features

- Sign in with a Google account (OAuth2 / OpenID Connect)
- Retrieve user data: email, name, avatar
- User session storage via signed cookies (`SessionMiddleware`)
- Separate profile page rendered with Jinja2 templates
- Special greeting for the "master" user (matched by email)
- Logout (`/logout`)

## Tech Stack

- [FastAPI](https://fastapi.tiangolo.com/) — web framework
- [Authlib](https://authlib.org/) — OAuth2 / OpenID Connect client
- [Jinja2](https://jinja.palletsprojects.com/) — HTML templating engine
- [Starlette SessionMiddleware](https://www.starlette.io/middleware/#sessionmiddleware) — cookie-based sessions
- [python-dotenv](https://pypi.org/project/python-dotenv/) — environment variables
- [Uvicorn](https://www.uvicorn.org/) — ASGI server

## Project Structure

```
OAuth2-testing/
+-- main.py              # main application file
+-- static/               # CSS and other static files
+-- templates/            # HTML templates (index.html, profile.html)
+-- test_fast_api.py       # test / helper script
+-- test_secret.py         # test / helper script
+-- .gitignore
L-- README.md
```

## Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_CLIENT_ID=your_client_id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your_client_secret
SECRET_KEY=random_string_for_signing_sessions
MASTER_MAIL=your_email@gmail.com
```

The app will be available at [http://127.0.0.1:8000](http://127.0.0.1:8000)

## How It Works

| Route | Description |
|---|---|
| `GET /` | Home page with a login button. If the user is already logged in — redirects to `/profile` |
| `GET /login` | Redirects to the Google authorization page |
| `GET /auth/callback` | Google redirects here after login; the authorization code is exchanged for a token and the user data is saved to the session |
| `GET /profile` | Profile page showing the user's name, email, and avatar |
| `GET /logout` | Clears the session and logs the user out |

User data (`email`, `name`, `given_name`, `picture`, `sub` — the unique Google ID) is returned by Google as part of the `id_token`, thanks to the requested scopes: `openid email profile`.

## Security Notes

- While the app is in **Testing** status in Google Cloud Console, only email addresses added to the **Test users** list can sign in
- `https` is required for production; `http://127.0.0.1` is only suitable for local development
- The `secret_key` used in `SessionMiddleware` protects cookies from tampering — keep it secret

