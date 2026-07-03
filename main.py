from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator
from typing import Optional

app = FastAPI(
    title="GigHub API",
    description="An API for managing freelance gig listings on GigHub - Admission No: C027-01-0833/2024",
    version="1.0.0"
)

ALLOWED_CATEGORIES = ["Marketing", "Data", "Consulting"]
ALLOWED_STATUSES = ["Open", "In Progress", "Closed"]
CURRENCY = "KES"

gigs_db = [
    {"id": 1, "title": "Social Media Campaign for Bakery", "description": "Plan and run a 4-week social media marketing campaign for a Nairobi bakery, including content calendar and ad targeting.", "category": "Marketing", "budget": 18000.0, "currency": CURRENCY, "status": "Open", "client_name": "Amina Wanjiru"},
    {"id": 2, "title": "Data Cleaning for Sales Records", "description": "Clean and standardize two years of messy sales data in Excel/CSV format, remove duplicates, and prepare it for analysis.", "category": "Data", "budget": 12000.0, "currency": CURRENCY, "status": "Open", "client_name": "Brian Otieno"},
    {"id": 3, "title": "Business Strategy Consulting", "description": "Provide a 3-session consulting engagement to help a small retail business improve its pricing and inventory strategy.", "category": "Consulting", "budget": 25000.0, "currency": CURRENCY, "status": "In Progress", "client_name": "Grace Achieng"},
    {"id": 4, "title": "SEO Audit and Optimization Plan", "description": "Conduct a full SEO audit of an existing website and deliver a prioritized action plan to improve search rankings.", "category": "Marketing", "budget": 15000.0, "currency": CURRENCY, "status": "Open", "client_name": "Kevin Mwangi"},
    {"id": 5, "title": "Dashboard Development in Power BI", "description": "Build an interactive Power BI dashboard summarizing monthly revenue, expenses, and customer growth trends.", "category": "Data", "budget": 30000.0, "currency": CURRENCY, "status": "Open", "client_name": "Faith Njeri"},
    {"id": 6, "title": "HR Policy Review Consulting", "description": "Review an existing employee handbook and HR policies, then recommend updates aligned to Kenyan labour law.", "category": "Consulting", "budget": 20000.0, "currency": CURRENCY, "status": "Closed", "client_name": "Samuel Kariuki"},
    {"id": 7, "title": "Email Marketing Automation Setup", "description": "Set up an automated email marketing funnel using Mailchimp for a subscription-based online store.", "category": "Marketing", "budget": 16500.0, "currency": CURRENCY, "status": "Open", "client_name": "Lucy Chebet"},
    {"id": 8, "title": "Customer Churn Analysis", "description": "Analyze historical customer data to identify churn patterns and present findings with visualizations.", "category": "Data", "budget": 22000.0, "currency": CURRENCY, "status": "In Progress", "client_name": "Peter Kamau"},
]


class GigCreate(BaseModel):
    title: str = Field(min_length=5, max_length=100)
    description: str = Field(min_length=20, max_length=500)
    category: str
    budget: float = Field(gt=0)
    client_name: str = Field(min_length=2, max_length=50)

    @field_validator("category")
    @classmethod
    def category_must_be_valid(cls, v):
        if v not in ALLOWED_CATEGORIES:
            raise ValueError(f"category must be one of {ALLOWED_CATEGORIES}")
        return v


class GigUpdate(BaseModel):
    budget: Optional[float] = Field(None, gt=0)
    status: Optional[str] = None

    @field_validator("status")
    @classmethod
    def status_must_be_valid(cls, v):
        if v is not None and v not in ALLOWED_STATUSES:
            raise ValueError(f"status must be one of {ALLOWED_STATUSES}")
        return v


@app.get("/gigs")
def get_gigs(category: Optional[str] = None, min_budget: Optional[float] = None, max_budget: Optional[float] = None):
    """
    Return all gigs, with optional filtering by category and min/max budget.
    """
    results = gigs_db
    if category:
        results = [g for g in results if g["category"].lower() == category.lower()]
    if min_budget is not None:
        results = [g for g in results if g["budget"] >= min_budget]
    if max_budget is not None:
        results = [g for g in results if g["budget"] <= max_budget]
    return results


@app.get("/gigs/search")
def search_gigs(q: str):
    """
    Search for gigs by title.
    """
    results = [g for g in gigs_db if q.lower() in g["title"].lower()]
    return results


@app.get("/gigs/{gig_id}")
def get_gig(gig_id: int):
    """
    Return a single gig by its ID.
    """
    for gig in gigs_db:
        if gig["id"] == gig_id:
            return gig
    raise HTTPException(status_code=404, detail="Gig not found")


@app.post("/gigs")
def create_gig(gig: GigCreate):
    """
    Create a new gig listing.
    """
    new_id = max([g["id"] for g in gigs_db]) + 1 if gigs_db else 1
    new_gig = {
        "id": new_id,
        "title": gig.title,
        "description": gig.description,
        "category": gig.category,
        "budget": gig.budget,
        "currency": CURRENCY,
        "status": "Open",
        "client_name": gig.client_name,
    }
    gigs_db.append(new_gig)
    return {"message": "Gig created successfully", "gig": new_gig}


@app.put("/gigs/{gig_id}")
def update_gig(gig_id: int, gig_update: GigUpdate):
    """
    Update a gig's budget or status.
    """
    for index, gig in enumerate(gigs_db):
        if gig["id"] == gig_id:
            if gig_update.budget is not None:
                gigs_db[index]["budget"] = gig_update.budget
            if gig_update.status is not None:
                gigs_db[index]["status"] = gig_update.status
            return {"message": "Gig updated successfully", "gig": gigs_db[index]}
    raise HTTPException(status_code=404, detail="Gig not found")


@app.delete("/gigs/{gig_id}")
def delete_gig(gig_id: int):
    """
    Delete a gig from the listings.
    """
    for index, gig in enumerate(gigs_db):
        if gig["id"] == gig_id:
            deleted_gig = gigs_db.pop(index)
            return {"message": "Gig deleted successfully", "gig": deleted_gig}
    raise HTTPException(status_code=404, detail="Gig not found")