# Implementation Plan: Operation Server Smash (Evil Corp Web App)

## Project Overview
Build a deliberately vulnerable web application for an educational workshop. The app teaches HTML, CSS, JavaScript, and the distinction between Frontend and Backend through a series of "hacking missions."

### Tech Stack
- **Backend:** Python with FastAPI (running on `localhost:8000`)
- **Frontend:** Plain HTML, CSS, and JavaScript (unminified for educational readability)
- **Assets:** `assets/evilcorp-hero.mp4`, `assets/evilcorp-spritemap.png`

---

## Implementation Steps

### Step 1: Project Infrastructure & Server Setup
- [ ] Initialize Python environment and install `fastapi` and `uvicorn`.
- [ ] Create a basic FastAPI application structure.
- [ ] Set up static file serving for `assets/` and a `static/` folder for CSS/JS.
- [ ] Verify server starts and responds at `http://localhost:8000`.

**Test:** Curl the root URL and verify the server is running.

### Step 2: Landing Page Implementation (`/`)
- [ ] Implement the "Evil Corp" landing page HTML structure.
- [ ] Add corporate content:
    - Tagline: "Clouding tomorrow, today."
    - Hero section using `assets/evilcorp-hero.mp4` (video background) or `assets/evilcorp-spritemap.png`.
    - About Us, Products (Aero-Obliterator 3000, Sludge-Tech Filters), and Testimonials.
    - Footer with fake links.
- [ ] **Vulnerability Implementation:** Insert a hidden `div` (e.g., `<div id="developer-note" style="display: none;">...</div>`) containing the portal URL within the "About Us" section.
- [ ] Apply CSS for a professional, sinister corporate look.

**Test:** Open browser, verify visual layout, and find the hidden div in Dev Tools.

### Step 3: Employee Portal Implementation (`/employee-portal-8821`)
- [ ] Create the portal HTML with a dark, intimidating aesthetic (monospace, red accents).
- [ ] Implement the "Security Vault" warning text and a form for the vault code.
- [ ] **Vulnerability Implementation:** Add a `<div>` containing `CODE: OMEGA-77` styled to be invisible (e.g., `color: white; background-color: white; user-select: none;`).
- [ ] Implement simple backend or frontend logic to validate the code `OMEGA-77` and redirect to `/dashboard`.

**Test:** Navigate to the portal, use Dev Tools to reveal the code, enter the code, and verify redirection to the dashboard.

### Step 4: Dashboard Implementation (`/dashboard`)
- [ ] Implement the control room UI (grids, status panels, map placeholders).
- [ ] Add the status panel ("Global Smog Levels", "Active Drones").
- [ ] Implement the "Disable Drones" button (initially `disabled`).
- [ ] Add auxiliary buttons ("Run Diagnostics", "Refresh Map") with simple alert pop-ups.
- [ ] **Vulnerability Implementation:** 
    - Define global JS variable `var securityClearance = "Level 1";`.
    - Implement `unlockControls()` function that checks if `securityClearance === "Maximum"` and enables the button.
    - Add a click handler to the "Disable Drones" button to alert "Drone systems offline...".

**Test:** Open dashboard, verify button is disabled, use the JS console to change `securityClearance` and run `unlockControls()`, then click the button.

### Step 5: Backend API Implementation (`/api/purchase`)
- [ ] Create a `POST /api/purchase` endpoint.
- [ ] Implement logic to:
    - Parse JSON payload: `{"item": string, "quantity": int, "price_per_unit": int}`.
    - Calculate `total_cost = quantity * price_per_unit`.
    - Return "Success" JSON if `total_cost <= 1,000,000,000`.
    - Return "Critical Error" (Win Condition) JSON if `total_cost > 1,000,000,000`.

**Test:** Use `curl` or a Python script (like `sabotage.py`) to send payloads and verify both success and win-condition responses.

### Step 6: Final End-to-End Validation
- [ ] Run through all 4 missions as described in the `student-guide.md`.
- [ ] Verify all vulnerabilities are exactly as specified.
- [ ] Ensure no code is minified and assets are loading correctly.
- [ ] Provide a simple `README.md` or `start.sh` to launch the server for the workshop.

**Test:** Complete the entire workshop sequence from homepage to bankrupting the company.
