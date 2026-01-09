from fastapi import HTTPException
from sqlalchemy.orm import Session

from database.db import SessionLocal
from database.models import User
from utils.password import hash_password, verify_password
from utils.jwt import create_access_token


class UserService:

    def _db(self) -> Session:
        return SessionLocal()

    # --------------------
    # REGISTER
    # --------------------
    def register(self, username, email, password, role):
        db = self._db()
        try:
            email = email.strip().lower()

            if db.query(User).filter(User.email == email).first():
                raise HTTPException(status_code=400, detail="Email already exists")

            user = User(
                username=username,
                email=email,
                password=hash_password(password),
                role=role
            )
            db.add(user)
            db.commit()
            db.refresh(user)

            return {"message": "User registered successfully"}
        finally:
            db.close()

    # --------------------
    # LOGIN
    # --------------------
    def login(self, email, password):
        db = self._db()
        try:
            email = email.strip().lower()

            user = db.query(User).filter(User.email == email).first()

            if not user or not verify_password(password, user.password):
                raise HTTPException(status_code=401, detail="Invalid credentials")

            token = create_access_token({
                "sub": user.email,
                "role": user.role
            })

            return {
                "message": "Login successful",
                "access_token": token,
                "token_type": "bearer"
            }
        finally:
            db.close()

    # --------------------
    # FORGOT PASSWORD (FIXED)
    # --------------------
    def forgot_password(self, email: str):
        db = self._db()
        try:
            email = email.strip().lower()
            print("Forgot password email:", email)  # DEBUG

            user = db.query(User).filter(User.email == email).first()

            if not user:
                return {
                    "success": False,
                    "message": "Email not found"
                }

            return {
                "success": True,
                "message": "Email verified. You can reset your password."
            }
        finally:
            db.close()

    # --------------------
    # RESET PASSWORD
    # --------------------
    def reset_password(self, email: str, new_password: str):
        db = self._db()
        try:
            email = email.strip().lower()

            user = db.query(User).filter(User.email == email).first()

            if not user:
                return {
                    "success": False,
                    "message": "Invalid email"
                }

            user.password = hash_password(new_password)
            db.commit()

            return {
                "success": True,
                "message": "Password reset successful"
            }
        finally:
            db.close()

    # --------------------
    # GET ALL USERS (ADMIN)
    # --------------------
    def get_all_users(self):
        db = self._db()
        try:
            users = db.query(User).order_by(User.id).all()
            return [
                {
                    "id": u.id,
                    "username": u.username,
                    "email": u.email,
                    "role": u.role
                }
                for u in users
            ]
        finally:
            db.close()

    # --------------------
    # CREATE USER (ADMIN)
    # --------------------
    def create_user(self, username, email, password, role):
        db = self._db()
        try:
            email = email.strip().lower()

            if db.query(User).filter(User.email == email).first():
                raise HTTPException(status_code=400, detail="Email already exists")

            user = User(
                username=username,
                email=email,
                password=hash_password(password),
                role=role
            )
            db.add(user)
            db.commit()
            db.refresh(user)

            return {
                "message": "User created successfully",
                "id": user.id
            }
        finally:
            db.close()

    # --------------------
    # UPDATE USER
    # --------------------
    def update_user(self, user_id, username, email, password, role):
        db = self._db()
        try:
            email = email.strip().lower()

            user = db.query(User).filter(User.id == user_id).first()
            if not user:
                raise HTTPException(status_code=404, detail="User not found")

            email_owner = db.query(User).filter(User.email == email).first()
            if email_owner and email_owner.id != user_id:
                raise HTTPException(status_code=400, detail="Email already exists")

            user.username = username
            user.email = email
            user.role = role

            if password and password.strip():
                user.password = hash_password(password)

            db.commit()
            db.refresh(user)

            return {
                "message": "User updated successfully",
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "role": user.role
                }
            }
        finally:
            db.close()

    # --------------------
    # CHANGE ROLE ONLY
    # --------------------
    def change_role(self, user_id, role):
        db = self._db()
        try:
            user = db.query(User).filter(User.id == user_id).first()
            if not user:
                raise HTTPException(status_code=404, detail="User not found")

            user.role = role
            db.commit()
            db.refresh(user)

            return {"message": "Role updated successfully"}
        finally:
            db.close()

    # --------------------
    # DELETE USER
    # --------------------
    def delete_user(self, user_id):
        db = self._db()
        try:
            user = db.query(User).filter(User.id == user_id).first()
            if not user:
                raise HTTPException(status_code=404, detail="User not found")

            db.delete(user)
            db.commit()

            return {"message": "User deleted successfully"}
        finally:
            db.close()
