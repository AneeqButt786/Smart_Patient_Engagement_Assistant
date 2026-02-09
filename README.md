# Smart Patient Engagement Assistant

## Overview

Multi-agent healthcare assistant that routes patient inquiries to specialized agents: Nurse Assistant (health advice, symptoms), Appointment Manager (scheduling, confirmation), and Lab Result Explainer (test interpretation).

## Features

- **Nurse Assistant** – Health advice, medications, recovery guidance; directs to emergency when needed.
- **Appointment Manager** – Confirm, reschedule, or cancel appointments; collects name, date/time, preferences.
- **Lab Result Explainer** – Plain-language explanation of lab metrics and ranges.

Orchestrator routes to the appropriate specialist and returns a clear response.

## Tech Stack

- Chainlit, openai-agents, python-dotenv

## Setup

1. `cd Smart_Patient_Engagement_Assistant`
2. `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and set `OPENAI_API_KEY`

## Run

```bash
chainlit run app.py
```

## Example Use Cases

- "What should I watch for after my surgery?"
- "I need to reschedule my appointment for next Tuesday."
- "Can you explain these lab results? Glucose 110, Cholesterol 220."

## Folder Structure

- `app.py` – Chainlit entry
- `agent_defs/` – Nurse, Appointment, Lab agents + orchestrator
- `services/` – (reserved)
- `utils/` – config, logging
- `config.py`, `.env.example`, `requirements.txt`, `README.md`
