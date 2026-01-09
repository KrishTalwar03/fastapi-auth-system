from fastapi import APIRouter, Depends, Form
from models.user_models import RegisterModel, LoginModel
from services.user_service import UserService
from utils.jwt import admin_required

router = APIRouter()
service = UserService()

# =========================
# AUTH ROUTES
# =========================

@router.post("/register")
def register(data: RegisterModel):
    return service.register(
        username=data.username,
        email=data.email,
        password=data.password,
        role=data.role
    )


@router.post("/login")
def login(data: LoginModel):
    return service.login(
        email=data.email,
        password=data.password
    )


# =========================
# FORGOT PASSWORD
# =========================
@router.post("/forgot-password")
def forgot_password(email: str = Form(...)):
    return service.forgot_password(email)


# =========================
# RESET PASSWORD  ✅ ADDED
# =========================
@router.post("/reset-password")
def reset_password(
    email: str = Form(...),
    new_password: str = Form(...)
):
    return service.reset_password(email, new_password)


# =========================
# ADMIN ROUTES (PROTECTED)
# =========================

@router.get("/admin/users", dependencies=[Depends(admin_required)])
def get_all_users():
    return service.get_all_users()


@router.post("/admin/users", dependencies=[Depends(admin_required)])
def create_user(data: RegisterModel):
    return service.create_user(
        username=data.username,
        email=data.email,
        password=data.password,
        role=data.role
    )


@router.put("/admin/users/{user_id}", dependencies=[Depends(admin_required)])
def update_user(user_id: int, data: RegisterModel):
    return service.update_user(
        user_id=user_id,
        username=data.username,
        email=data.email,
        password=data.password,
        role=data.role
    )


@router.put("/admin/users/{user_id}/role", dependencies=[Depends(admin_required)])
def change_user_role(user_id: int, role: str):
    return service.change_role(
        user_id=user_id,
        role=role
    )


@router.delete("/admin/users/{user_id}", dependencies=[Depends(admin_required)])
def delete_user(user_id: int):
    return service.delete_user(user_id)
