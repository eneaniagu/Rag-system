import os
import dotenv
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger as loguru_logger


from src.api.routes.health_routes import router as health_router


#load environment var from the .env file
dotenv.load_dotenv()


# logger setup

# logger = setup_logging()
#


#----------------
#FASTAPI APPLICATION
#------------------

app = FastAPI()

# log the allow origins
# allowed_origins = os.getenv("ALLOWED_ORIGINS", "").split(",")
# logger.info(f"CORS allowed origins: {allowed_origins}")
#
# app.add_middleware(
#     CORSMiddleware,
#     allowed_origins=allowed_origins,
#     allow_credentials=True,
#     allow_methods=["GET", "POST", "OPTIONS"],
#     allow_headers=["Authorization", "Content-Type"]
# )
#
# app.add_middleware(loggingMiddleware)


#-----------------
# Routers
#-----------------

app.include_router(health_router, tags=["health"])


if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8080)) #cloud run provider port env var

    uvicorn.run(
        "src.api.main:app",
        host="0.0.0.0",
        port=port,
        log_level="info",
        reload=True, #enable auto reload for development
    )



