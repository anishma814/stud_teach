from fastapi import APIRouter

from database import SessionLocal

from models.user import User

from schemas.user_schema import (
    UserCreate,
    LoginSchema
)

from auth.hashing import (
    hash_password,
    verify_password
)

from auth.jwt_handler import (
    create_access_token
)

router = APIRouter()


##############################

@router.post("/register")
def register(user: UserCreate):

    db = SessionLocal()

    hashed_pwd = hash_password(
        user.password 
    )

    new_user = User(
        username=user.username,
        password=hashed_pwd
    )

    db.add(new_user)

    db.commit()

    return {
        "message": "User created"
    }




########################################
@router.post("/login")
def login(user: LoginSchema):

    db = SessionLocal()

    db_user = db.query(User).filter(
        User.username == user.username
    ).first()

    if not db_user:

        return {
            "message": "Invalid username"
        }

    valid = verify_password(
        user.password,
        db_user.password
    )

    if not valid:

        return {
            "message": "Invalid password"
        }

    access_token = create_access_token(
        {"sub": db_user.username}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }