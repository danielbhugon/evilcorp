# Operation: Server Smash - Educational Environment

This is a deliberately vulnerable web application designed for the "Operation: Server Smash" educational workshop. It teaches core web development fundamentals through a simulated hacking scenario.

## Setup and Installation

### Prerequisites
- Python 3.7+
- `pip` (Python package manager)

### Installation
1. Clone this repository to your local machine.
2. Install the required dependencies:
   ```bash
   pip install fastapi uvicorn
   ```

### Running the Application
Start the server using the following command:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```
The application will be available at `http://localhost:8000`.

## Educational Missions

This environment is designed to be explored using Browser Developer Tools (F12).

1. **The Skeleton (HTML)**: Find the hidden comment on the homepage to discover the secret portal URL.
2. **The Disguise (CSS)**: Use the Inspector to reveal the hidden vault code on the employee portal.
3. **The Muscle (JavaScript)**: Use the Console to manipulate the `securityClearance` variable and unlock the drone controls.
4. **The Brain (Backend)**: Use a Python script to send a manipulated API request to bankrupt Evil Corp.

## Project Structure
- `main.py`: FastAPI server and API endpoints.
- `static/`: Frontend HTML, CSS, and JS.
- `assets/`: Media assets (videos, images).
- `docs/`: Workshop specifications and guides.
