from fastapi.security import OAuth2PasswordBearer
from jose import jwt
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
from dotenv import load_dotenv
import os


load_dotenv()

os.getenv("SECRET_KEY")


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))


def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt



from fastapi import APIRouter, HTTPException, Depends, status, Depends
from fastapi.security import OAuth2PasswordBearer

from sqlalchemy.orm import Session
from sqlalchemy import select

from api.oauth2 import SECRET_KEY, ALGORITHM
from db.models import User
from db.orm import get_session
from api.models import UserLogin, Token

from api import utils, oauth2
from fastapi import HTTPException, status, Depends
from jose import jwt, JWTError
from api.models import TokenData


router = APIRouter(tags=["authentication"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

@router.post("/login", response_model=Token)
def login(user_credentials: UserLogin, session: Session = Depends(get_session)):
    with session:
        stmt = select(User).where(User.username == user_credentials.username)
        user = session.scalars(stmt).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Incorrect username or password")
    if not utils.verify(user_credentials.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Incorrect username or password")

    payload = {
        "user_id": user.id_number,
        "is_admin": user.is_admin
    }
    access_token = oauth2.create_access_token(data=payload)
    return {"access_token": access_token, "token_type": "bearer"}

def verify_access_token(token: str, credentials_exception: HTTPException):
    try:
        payload = jwt.decode(token, SECRET_KEY, ALGORITHM)
        user_id = payload.get("user_id")
        if user_id is None:
            raise credentials_exception

        token_data = TokenData(user_id=user_id)
        return token_data
    except JWTError:
        raise credentials_exception

def verify_access_token_is_admin(token: str, credentials_exception: HTTPException):
    try:
        payload = jwt.decode(token, SECRET_KEY, ALGORITHM)
        user_id = payload.get("user_id")
        id_admin = payload.get("is_admin")
        print(f'qqqqqqqqqqqqqq: {id_admin}')
        if id_admin is None:
            raise credentials_exception

        token_data = TokenData(user_id=user_id, is_admin=id_admin)
        return token_data
    except JWTError:
        raise credentials_exception


def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )
    return verify_access_token(token, credentials_exception)

def get_current_user_is_admin(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="Could not validate credentials for admin",
        headers={"WWW-Authenticate": "Bearer"}
    )
    return verify_access_token_is_admin(token, credentials_exception)