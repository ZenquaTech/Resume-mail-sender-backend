from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.generate import router as generate_router
from routes.send import router as send_router

app = FastAPI(
    title="LinkedIn Post Bot",
    description="Extract LinkedIn post info, generate personalized emails, and send them with your resume attached.",
    version="1.0.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(generate_router, prefix="/api", tags=["Generate"])
app.include_router(send_router, prefix="/api", tags=["Send"])


@app.get("/", tags=["Health"])
async def root():
    return {
        "status": "running",
        "message": "LinkedIn Post Bot API is live! Visit /docs for Swagger UI.",
    }
