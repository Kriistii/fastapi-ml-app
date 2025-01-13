from fastapi import FastAPI, HTTPException
import numpy as np
import os
from dotenv import load_dotenv
import logging
from fastapi.responses import JSONResponse

# Load environment variables from .env file
load_dotenv()

app = FastAPI()

logging.basicConfig(
    filename="app.log",  # Log file path
    level=logging.INFO,  # Set log level (can be DEBUG, INFO, WARNING, ERROR, CRITICAL)
    format="%(asctime)s - %(levelname)s - %(message)s",  # Log format
    datefmt="%Y-%m-%d %H:%M:%S",  # Date format
)
logger = logging.getLogger(__name__)

# Fetch environment variables
api_key = os.getenv("API_KEY")
debug_mode = os.getenv("DEBUG_MODE", "False").lower() in ("true", "1", "t")


@app.get("/")
def read_root():
    print(f"API_KEY: {api_key}, DEBUG_MODE: {debug_mode}")
    return {
        "message": "Welcome to FastAPI with Docker!",
        "debug_mode": debug_mode,
        "api_key": api_key,
    }


@app.get("/predict")
def predict():
    print("task 1 - commit 2")
    random_data = np.random.randn(5)
    prediction = np.mean(random_data)
    return {"prediction": prediction, "data": random_data.tolist()}


@app.get("/divide")
async def divide_numbers():
    try:
        a = 5
        b = 0
        # Perform division and handle division by zero
        result = a / b
        logger.info(f"Returning result of division {a} / {b} = {result}")
        return {"result": result}
    except ZeroDivisionError as e:
        # Log error and return JSON response with error message
        logger.error(f"Error occurred while dividing: {e}")
        return JSONResponse(
            status_code=400, content={"error": "Division by zero is not allowed"}
        )
    except Exception as e:
        # Log unexpected errors and return JSON response with generic error message
        logger.error(f"Unexpected error occurred: {e}")
        return JSONResponse(status_code=500, content={"error": "Internal server error"})
