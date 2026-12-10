import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from .routes import submit, viva, report, admin

app = FastAPI(title="VivaPilot API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(submit.router, prefix="/api", tags=["submit"])
app.include_router(viva.router, prefix="/api", tags=["viva"])
app.include_router(report.router, prefix="/api", tags=["report"])
app.include_router(admin.router, prefix="/api", tags=["admin"])

@app.get("/api/health")
async def health():
    return {"status": "ok"}

# Serve React build in production
DIST = os.path.join(os.path.dirname(__file__), "..", "..", "frontend", "dist")
if os.path.isdir(DIST):
    app.mount("/assets", StaticFiles(directory=os.path.join(DIST, "assets")), name="assets")

    @app.get("/{full_path:path}")
    async def serve_spa(full_path: str):
        file_path = os.path.join(DIST, full_path)
        if full_path and os.path.isfile(file_path):
            return FileResponse(file_path)
        return FileResponse(os.path.join(DIST, "index.html"))