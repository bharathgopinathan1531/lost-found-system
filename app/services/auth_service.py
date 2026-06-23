from sqlalchemy.orm import Session

from app.models.user import User

from app.security import (
    hash_password,
    verify_password,
    create_access_token
)


def register_user(data, db: Session):

    existing_user = db.query(User).filter(
        User.email == data.email
    ).first()

    if existing_user:
        return {"message": "Email already exists"}

    user = User(
        name=data.name,
        email=data.email,
        password=hash_password(
            data.password
        )
    )

    db.add(user)

    db.commit()

    db.refresh(user)

    return {
        "message": "User registered successfully"
    }


def login_user(data, db: Session):

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        return {
            "message": "Invalid credentials"
        }

    if not verify_password(
        data.password,
        user.password
    ):
        return {
            "message": "Invalid credentials"
        }

    token = create_access_token(
        {"sub": user.email}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }