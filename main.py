from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, RedirectResponse
import os

app = FastAPI()

# Serve static files from the 'static' directory
app.mount("/static", StaticFiles(directory="static"), name="static")

# Serve assets from the 'assets' directory
app.mount("/assets", StaticFiles(directory="assets"), name="assets")

@app.get("/")
async def read_root():
    return FileResponse("static/index.html")

@app.get("/employee-portal-8821")
async def read_portal():
    return FileResponse("static/portal.html")

@app.get("/dashboard")
async def read_dashboard():
    return FileResponse("static/dashboard.html")

@app.post("/portal/verify")
async def verify_portal(request: Request):
    data = await request.json()
    code = data.get("code")
    if code == "OMEGA-77":
        return {"status": "success", "redirect": "/dashboard"}
    return {"status": "error", "message": "Invalid Security Vault Code."}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
