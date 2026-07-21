from fastapi import FastAPI

# Initialize the application
app = FastAPI(title="Macroeconomic Analysis API")

@app.get("/health")
async def health_check():
    """
    A simple endpoint to verify the API is running 
    and ready to accept data.
    """
    return {
        "status": "healthy",
        "service": "macro-api",
        "message": "Backend engine is operational."
    }