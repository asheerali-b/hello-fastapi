from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}


@app.get("/hello", response_class=HTMLResponse)
def hello_page():
    return """
    <html>
        <head>
            <title>Hello FastAPI</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    background: linear-gradient(135deg, #e0f7fa, #f5f5f5);
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    margin: 0;
                }
                .card {
                    background: white;
                    padding: 40px 60px;
                    border-radius: 16px;
                    box-shadow: 0 10px 25px rgba(0,0,0,0.1);
                    text-align: center;
                }
                h1 {
                    color: #0d47a1;
                    margin-bottom: 10px;
                }
                p {
                    color: #333;
                    font-size: 18px;
                }
            </style>
        </head>
        <body>
            <div class="card">
                <h1>Hello, FastAPI!</h1>
                <p>Welcome to your simple UI page.</p>
            </div>
        </body>
    </html>
    """
