from pydantic import BaseModel, EmailStr


# ---------- AUTH ----------
class RegisterModel(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str = "user"


class LoginModel(BaseModel):
    email: EmailStr
    password: str


# ---------- ADMIN ----------
class AdminCreateUserModel(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str


# ---------- PASSWORD ----------
class ChangePasswordModel(BaseModel):
    old_password: str
    new_password: str


class ForgotPasswordModel(BaseModel):
    email: EmailStr


class ResetPasswordModel(BaseModel):
    new_password: str
