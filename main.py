from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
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

@app.post("/api/purchase")
async def purchase_drones(request: Request):
    data = await request.json()
    quantity = data.get("quantity", 0)
    price = data.get("price_per_unit", 5000)

    total_cost = quantity * price

    if total_cost > 1000000000:
        return {
            "status": "Critical Error",
            "message": f"Bank account overdrawn by ${total_cost}. Evil Corp is bankrupt. You win."
        }
    else:
        return {
            "status": "Success",
            "message": f"Order placed. Total cost: ${total_cost}"
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
