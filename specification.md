
# Evil Corp Local Environment Spec

**Tech Stack:** Python (FastAPI or Flask) for backend, plain HTML/CSS/JS for frontend.
**Execution:** Run locally on `localhost:8000`.

### Route 1: The Landing Page (`GET /`)

* **Purpose:** Teach HTML structure and comments.
* **UI:** A generic, corporate "Evil Corp" public-facing homepage.
* **Vulnerability:** In the raw HTML, include an inline comment pointing to the secret portal.
* **Code Requirement:**
```html

```



### Route 2: The Portal (`GET /employee-portal-8821`)

* **Purpose:** Teach CSS manipulation.
* **UI:** A restricted access page asking for a vault code.
* **Vulnerability:** The vault code is hardcoded into an HTML `<div>` but hidden via CSS.
* **Code Requirement:**
```html
<div id="vault-code" style="color: white; background-color: white; user-select: none;">
    CODE: OMEGA-77
</div>

```


*Note: Students must use Dev Tools to change the color/background-color to reveal the text.*
* Form submission validates `OMEGA-77`. On success, redirects to `/dashboard`.



### Route 3: The Dashboard (`GET /dashboard`)

* **Purpose:** Teach JavaScript console interaction and DOM state.
* **UI:** A control panel with a prominent, disabled "Disable Drones" button.
* **Vulnerability:** Client-side validation relies on a global variable and a poorly secured function.
* **Code Requirement:**
```html
<button id="disable-btn" disabled>Disable Drones</button>
<script>
    var securityClearance = "Level 1";

    function unlockControls() {
        if (securityClearance === "Maximum") {
            document.getElementById('disable-btn').disabled = false;
            document.getElementById('disable-btn').classList.add('active-glow');
        } else {
            console.error("Access Denied: Insufficient Clearance.");
        }
    }

    document.getElementById('disable-btn').addEventListener('click', () => {
        alert("Drone systems offline. Awaiting backend confirmation...");
    });
</script>

```



### Route 4: The Backend API (`POST /api/purchase`)

* **Purpose:** Teach Backend vs. Frontend concepts and server-side vulnerabilities (Parameter Tampering).
* **Behavior:** Accepts a JSON payload for drone orders.
* **Vulnerability:** The server blindly trusts the `price_per_unit` passed from the client instead of looking it up in a secure database.
* **Code Requirement (Python/FastAPI example):**
```python
@app.post("/api/purchase")
async def purchase_drones(request: Request):
    data = await request.json()
    quantity = data.get("quantity", 0)
    price = data.get("price_per_unit", 5000)

    total_cost = quantity * price

    if total_cost > 1000000000:
        return {"status": "Critical Error", "message": f"Bank account overdrawn by ${total_cost}. Evil Corp is bankrupt. You win."}
    else:
        return {"status": "Success", "message": f"Order placed. Total cost: ${total_cost}"}

```
