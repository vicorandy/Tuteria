# Case Study: Intermediate Backend & Frontend Tasks

This repository contains the solution for the Medbuddy Case Study, covering both the Backend refactoring and the Frontend UI development.

## 1. Backend Task: Notification Integration Refactoring

### The Problem
Existing utility called Postmark/CDN service directly. New technical decision requires all 3rd party integrations to route through automation workflow tools.

### The Solution
Implemented a centralized `IntegrationsManager` that:
- Abstracts all 3rd party calls through a generic `dispatch_to_workflow` method.
- Automatically handles environment-specific logic (Staging vs Production) using `settings.APP_ENVIRONMENT`.
- Enriches every outgoing payload with metadata (timestamp, source, environment) for better traceability in the automation tool.

### Files
- `utils/integrations.py`: Core utility with `dispatch_to_workflow` and specific email wrappers.
- `mock_settings.py`: Demonstration of environment configuration.
- `verify_integration.py`: Automated test script to verify URL selection and payload formatting.

### Running Verification
```bash
python verify_integration.py
```

---

## 2. Frontend Task: Referral Workflow Trigger UI

### The Problem
Create a Next.js (App Router) interface to trigger the referral email workflow.

### The Solution
Built a premium, responsive UI featuring:
- **Glassmorphic Design**: Modern, semi-transparent components with smooth animations.
- **Dynamic Form**: Captures recipient details, referrer info, course selection, and environment context.
- **API Proxy**: A Next.js API Route (`/api/trigger-workflow`) that handles the logic of communicating with the automation tool.

### Key Files
- `frontend/app/page.tsx`: The main interactive dashboard.
- `frontend/app/globals.css`: Custom design system and CSS variables.
- `frontend/app/api/trigger-workflow/route.ts`: API handler for the workflow trigger.

### Running Frontend
```bash
cd frontend
npm install
npm run dev
```
Open [http://localhost:3000](http://localhost:3000) to view the UI.

---

## Submission Checklist
- [x] Backend implementation follows global technical decisions.
- [x] Environment-specific logic handles Staging and Production.
- [x] Frontend uses Next.js App Router.
- [x] UI is premium and responsive.
- [x] End-to-end integration verified.
