import os
from fastapi import Header, HTTPException, status

ADMIN_KEY = os.getenv("ADMIN_API_KEY", "changeme")

async def require_admin(x_admin_key: str = Header(default="")):
    if x_admin_key != ADMIN_KEY:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid admin key")
