from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}


def build_hello_page(title: str):
    return f"""
    <html>
        <head>
            <title>{title}</title>
            <style>
                * {{ box-sizing: border-box; }}
                body {{
                    margin: 0;
                    min-height: 100vh;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
                    background: radial-gradient(circle at top, #eef9ff 0%, #dfeeff 30%, #cfe3ff 100%);
                    color: #1f2937;
                }}
                .card {{
                    width: min(90vw, 520px);
                    background: rgba(255, 255, 255, 0.9);
                    backdrop-filter: blur(8px);
                    border: 1px solid rgba(255,255,255,0.6);
                    border-radius: 22px;
                    box-shadow: 0 20px 45px rgba(37, 99, 235, 0.18);
                    padding: 42px 32px;
                    text-align: center;
                }}
                .badge {{
                    display: inline-block;
                    padding: 8px 14px;
                    background: #dbeafe;
                    color: #1d4ed8;
                    border-radius: 999px;
                    font-size: 12px;
                    font-weight: 700;
                    letter-spacing: 0.08em;
                    text-transform: uppercase;
                    margin-bottom: 18px;
                }}
                h1 {{
                    margin: 0;
                    font-size: clamp(2rem, 4vw, 3rem);
                    color: #0f172a;
                }}
                p {{
                    margin-top: 14px;
                    font-size: 1.05rem;
                    color: #475569;
                }}
            </style>
        </head>
        <body>
            <div class="card">
                <div class="badge">FastAPI</div>
                <h1>{title}</h1>
                <p>Welcome to your simple UI page.</p>
            </div>
        </body>
    </html>
    """


@app.get("/hello/{name}", response_class=HTMLResponse)
def hello_page(name: str):
    return build_hello_page(f"Hello, {name}!")


@app.get("/hello", response_class=HTMLResponse)
def hello_default():
    return build_hello_page("Hello!")
