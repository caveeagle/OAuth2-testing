from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/")

def home():
    html_content = """
    <html>
        <head>
            <title>Fast API</title>
        </head>
        <body>
            <h1>Fast API</h1>
            <p>This is a sample for FastAPI</p>
        </body>
    </html>
    """
    return HTMLResponse(content=html_content)
    