from fastapi import FastAPI

# FastAPI() creates our backend application. 

app = FastAPI(
    title="AI Expense Tracker API",
    description="Backend for AI Expense Tracker",
    version="1.0.0"
)

# home() is the function executed when someone accesses that endpoint.

@app.get("/")
def home():
    # return sends a Python dictionary, which FastAPI converts into a JSON response.
    return {
        "message": "Welcome to AI Expense Tracker API"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Backend is running successfully"
    }
