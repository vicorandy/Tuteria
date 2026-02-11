# Submission Guide - Tuteria Project

This project contains a Next.js frontend and a Python backend integration test suite. It is optimized to run on Replit.

## How to Run

### 1. Start the Project
Click the **"Run"** button at the top of the Replit interface. This will:
- Install frontend dependencies (`npm install`).
- Start the Next.js development server.
- Automatically execute the `verify_integration.py` test script.

### 2. View the Frontend
Once the "Run" command starts, a web tab will appear in Replit displaying the Next.js application.

### 3. Run Tests Manually
If you want to run the Python integration tests again manually, use the following command in the shell:
```bash
python verify_integration.py
```

## Project Structure
- `frontend/`: Next.js application.
- `utils/integrations.py`: Core logic for dispatching actions to the workflow automation tool.
- `verify_integration.py`: Automated test suite for environment-specific behaviors.
- `mock_settings.py`: Configuration for staging and production environments.
