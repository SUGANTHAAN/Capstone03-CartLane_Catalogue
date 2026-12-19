"""CartLane catalogue service with built-in frontend (Capstone 03). Learners do not modify this file."""
import os

from fastapi import Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from platform_lib import create_app, seeded_random

CATS = ["lighting", "furniture", "kitchen", "decor", "outdoor"]
NOUNS = {"lighting": ["lamp", "pendant", "sconce"], "furniture": ["chair", "table", "shelf"],
         "kitchen": ["kettle", "pan", "knife"], "decor": ["vase", "mirror", "frame"], "outdoor": ["planter", "bench", "lantern"]}
ADJ = ["oak", "brass", "matte", "linen", "copper", "nordic", "terracotta", "walnut"]


def build():
    r = seeded_random()
    out = []
    for i in range(200):
        c = CATS[i % 5]
        out.append({"sku": f"SKU-{i + 1}", "name": f"{r.choice(ADJ).title()} {r.choice(NOUNS[c])}", "category": c,
                    "price": r.randrange(199, 24999, 50), "stock": r.randint(0, 80)})
    return out


PRODUCTS = build()
BY_SKU = {p["sku"]: p for p in PRODUCTS}


def ready():
    if os.getenv("BROKEN_HEALTH", "false").lower() == "true":
        return False, {"reason": "BROKEN_HEALTH=true (rollback drill)"}
    return True, {"products": len(PRODUCTS)}


app = create_app("cartlane-catalogue", ready_check=ready)
HERE = os.path.dirname(os.path.abspath(__file__))
app.mount("/static", StaticFiles(directory=os.path.join(HERE, "static")), name="static")


@app.get("/")
def index():
    return FileResponse(os.path.join(HERE, "static", "index.html"), headers={"Cache-Control": "no-cache"})


@app.get("/products")
def products(request: Request, q: str = "", category: str = "", page: int = 1, size: int = 20):
    if size < 1 or size > 50 or page < 1:
        return JSONResponse({"code": "INVALID_PAGINATION", "detail": "1 <= size <= 50, page >= 1"}, status_code=400)
    rows = [p for p in PRODUCTS if (not q or q.lower() in p["name"].lower()) and (not category or p["category"] == category)]
    start = (page - 1) * size
    return {"total": len(rows), "page": page, "size": size, "items": rows[start:start + size],
            "nextPage": page + 1 if start + size < len(rows) else None}


@app.get("/products/{sku}")
def product(sku: str):
    p = BY_SKU.get(sku)
    return p if p else JSONResponse({"code": "NOT_FOUND"}, status_code=404)
