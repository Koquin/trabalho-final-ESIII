from fastapi import FastAPI
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
import os
import uvicorn
from src.routers.auth_router import router as auth_router
from src.middleware.cors_middleware import configure_cors

load_dotenv()

def create_app():
    """Create and configure FastAPI app"""
    app = FastAPI(
        title="Animal Hotels Backend",
        description="Backend API para o sistema de hotéis de animais",
        version="1.0.0"
    )
    
    configure_cors(app)
    
    app.include_router(auth_router)
    
    @app.get("/api/health")
    async def health():
        return JSONResponse(
            status_code=200,
            content={"success": True, "message": "Backend is running"}
        )
    
    return app


app = create_app()


if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    
    print(f"🚀 Starting backend server on http://localhost:{port}")
    print(f"📝 Frontend URL: {os.getenv('FRONTEND_URL', 'http://localhost:5173')}")
    print(f"📚 API Docs: http://localhost:{port}/docs")
    
    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=port,
        reload=True
    )
