### Output 1: Student Pack

# Operation: Server Smash

**Target:** Evil Corp Global Network
**Objective:** Dismantle their operations from the inside out using web development fundamentals.

Welcome to the resistance. Evil Corp is planning to deploy a fleet of pollution-spewing drones, and their entire operation is managed through their central website. They think their security is impenetrable. They are wrong.

You don't need to build a website from scratch to stop them; you just need to understand how theirs is built. You will use the browser's Developer Tools (your x-ray glasses) and Python (your grappling hook) to tear down their defenses.

---

### Mission 1: The Skeleton (HTML)

HTML (HyperText Markup Language) is the skeleton of a website. It provides the structure, the text, and the links. Evil Corp’s developers are lazy and often leave secret notes and hidden doors in their HTML code.

**Your Task:**

1. Navigate to `http://localhost:8000/`.
2. Right-click anywhere on the page and select **Inspect** (or press `F12`).
3. Look at the `Elements` tab. This is the HTML structure.
4. Click the arrows to expand the `<header>` and `<body>` tags.
5. Find the hidden developer note (a <div> with "display: none") to locate the URL for the secret employee portal.

### Mission 2: The Disguise (CSS)

CSS (Cascading Style Sheets) is the skin and clothing of a website. It controls colors, fonts, layouts, and visibility. Evil Corp uses CSS to hide critical access codes right in front of us. The code is on the page, but they’ve styled it to be invisible.

**Your Task:**

1. Navigate to the secret portal URL you found in Mission 1.
2. Open your Developer Tools again and use the **Element Selector** icon (the mouse cursor in a box at the top left of the Dev Tools).
3. Hover over the large blank space under the "Security Vault" heading and click it.
4. In the `Styles` tab on the right, look at the CSS rules applied to that element.
5. Find the rule that says `color: white;` (on a white background) or `opacity: 0;`.
6. Uncheck the box next to that CSS rule, or click the color square and change it to black. Read the access code.

### Mission 3: The Muscle (JavaScript)

JavaScript is the brain and muscle of a website. It makes things happen—buttons click, pop-ups appear, and security checks run. Evil Corp’s portal has a big red "Disable Drones" button, but it’s locked by a JavaScript function.

**Your Task:**

1. Enter the access code from Mission 2 to enter the Main Dashboard.
2. Notice the "Disable Drones" button is greyed out.
3. Look at the `<script>` element of the html, here you can see the javascript files which control the interface.
4. Open Developer Tools and go to the **Console** tab. This is where you can write and execute JavaScript directly in the browser.
5. Evil Corp's code relies on a variable called `securityClearance`. Type `securityClearance` into the console and press Enter. It will say `"Level 1"`.
6. Examine the javascript and try to figure out what value `securityClearance` needs to have to access the controls. Once you know that, type `securityClearance = "<whatever value you found>";` in the console and press Enter.
7. Now, type the function `unlockControls()` and press Enter to reset the controls and see if you were correct. Click the button!

### Mission 4: The Brain (Frontend vs. Backend)

You disabled the drones on *your* screen (the Frontend), but the server (the Backend) still thinks the order is going through. The Frontend is what you see in the browser; the Backend is the distant computer processing the data. Evil Corp's backend API receives orders for drones and charges them to the company account.

We need to sabotage the order by changing the price of the drones to bankrupt them.

**Your Task:**

1. Open the file `sabotage.py` in your code editor.
2. This Python script uses the `requests` library to talk directly to Evil Corp's Backend server, bypassing the browser entirely.
3. Review the payload data. They are ordering 10,000 drones at $5,000 each.
4. Modify the Python dictionary to change the `price_per_unit` to `$999999999`.
5. Run the script. If successful, the server will process the massive transaction, draining their accounts and completing your mission.

```python
# sabotage.py
import requests

url = "http://localhost:8000/api/purchase"

# The data we are sending to the server
payload = {
    "item": "Pollution Drone",
    "quantity": 10000,
    "price_per_unit": 5000  # MISSION: Change this value!
}

print("Sending manipulated order to Evil Corp Server...")
response = requests.post(url, json=payload)

print("Server Response:")
print(response.json())

```

