from fastapi import Header, HTTPException

API_KEY = "mysecretkey123"

def authenticate(x_api_key: str = Header(...)):
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )
