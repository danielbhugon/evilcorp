# Developer Handover: Operation Server Smash (Evil Corp Web App)

## Project Overview

This project involves building a deliberately vulnerable, locally hosted web application. It serves as the interactive environment for an educational workshop targeting 10-15-year-old students.

The primary objective is to teach core web development concepts—HTML structure, CSS manipulation, JavaScript logic, and Frontend vs. Backend architecture—by framing the learning process as a "hack" to take down a fictional villainous company.

The application must be simple to run (e.g., a single command to start a local Python server) and strictly adhere to the vulnerabilities outlined in the accompanying technical specification. Security flaws must be exact, predictable, and accessible using standard browser Developer Tools. Do not minify HTML, CSS, or JS; the code must remain readable for educational purposes.

---

## Evil Corp: Company Lore & Site Content

To make the application engaging and realistic to explore, populate the site with the following corporate content. It should read as aggressively corporate and passively sinister.

**Company Name:** E.V.I.L. (Eco-Visionary Initiatives Limited) Corp.
**Public Tagline:** "Clouding tomorrow, today."

### Homepage Content (`/`)

* **Hero Banner:** A sweeping video or image of a grey, smog-filled sky with the text: "Innovating the Atmosphere."
* **About Us Section:** "At E.V.I.L. Corp, we believe the sun is too bright and the air is too clear. Our mission is to deploy cutting-edge atmospheric modification logistics to ensure a consistent, profitable gloom worldwide. We are pioneers in localized weather suppression."
* **Products Section:**
* *The Aero-Obliterator 3000:* Our flagship pollution drone. Capable of reducing visibility to zero within a three-mile radius in under ten minutes.
* *Sludge-Tech Filters:* Filters that extract clean water and pump the remaining sludge directly into local ecosystems.


* **Testimonials:** "Since E.V.I.L. Corp moved into town, I haven't needed to buy sunscreen once!" - Local Resident.
* **Footer:** Standard copyright info, fake links to "Investor Relations," "Legal," and "Ethics Committee (Disbanded)."
* **The Payload:** Hide the `` pointing to the `/employee-portal-8821` somewhere within the About Us HTML block.

### Employee Portal Content (`/employee-portal-8821`)

* **Aesthetic:** Stark contrast to the homepage. Dark mode, monospace fonts, red accents. Minimalist and intimidating.
* **Header:** "RESTRICTED ACCESS. E.V.I.L. CORP INTRANET."
* **Warning Text:** "Unauthorized access will result in immediate drone deployment to your location. Enter your Security Vault clearance code to proceed."
* **The Payload:** The vault code (`OMEGA-77`) must be hidden beneath the warning text using CSS (`color: white` or `opacity: 0` on a white background element).

### Dashboard Content (`/dashboard`)

* **Aesthetic:** A utilitarian control room interface. Grids, blinking status lights, map placeholders.
* **Status Panel:** * "Global Smog Levels: Optimal (87%)"
* "Active Drones in Sector 4: 10,000"
* "Sunlight Penetration: Unacceptably High in Sector 7"


* **Action Panel:** Contains the disabled "Disable Drones" button. Include smaller, functional (but harmless) buttons like "Run Diagnostics" (pops up a benign alert) or "Refresh Map" to make the interface feel alive.
* **The Payload:** The global JavaScript variable `securityClearance = "Level 1"` must govern the state of the "Disable Drones" button.

### Backend API Constraints (`/api/purchase`)

* The API does not need a real database. In-memory state or simply returning dynamic JSON responses based on the request payload is sufficient.
* Ensure the API returns clear, humorous JSON error messages when the students successfully manipulate the `price_per_unit` to bankrupt the company, signaling the end of the workshop.
