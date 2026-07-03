**Admission Number:** C027-01-0833/2024

A FastAPI-based REST API for managing freelance gig listings on GigHub, a Nairobi-based freelancing platform connecting freelancers with clients.

## Dataset

- **Number of gigs:** 8 (5 + last digit of xxxx, which is 3)
- **Categories:** Marketing, Data, Consulting (xxxx = 0833 is odd)
- **Currency:** KES (first two digits of xxxx = 08, which is < 10)

## Features

- List all gigs, with optional filtering by category, min_budget, and max_budget
- Retrieve a single gig by ID
- Search gigs by title
- Create a new gig (with validation)
- Update a gig's budget or status
- Delete a gig

## Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/gigs` | GET | Return all gigs, with optional filtering by category and min/max budget |
| `/gigs/{gig_id}` | GET | Return a single gig by ID (404 if not found) |
| `/gigs/search` | GET | Search gigs by title (query param `q`) |
| `/gigs` | POST | Create a new gig |
| `/gigs/{gig_id}` | PUT | Update a gig's budget or status |
| `/gigs/{gig_id}` | DELETE | Delete a gig (404 if not found) |

## Running locally

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

Then visit `http://127.0.0.1:8000/docs` for the interactive Swagger UI.

## Tech Stack

- Python
- FastAPI
- Pydantic
