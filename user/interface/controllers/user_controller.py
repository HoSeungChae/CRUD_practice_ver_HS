from fastapi import APIRouter, Depends, Query
from dependency_injector.wiring import inject, Provide
from fastapi.security import OAuth2PasswordRequestForm
from user.application.user_service import UserService
from user.domain.user import User
from user.interface.schemas import UserCreateDTO, UserUpdateDTO, GetUserResponse, UpdateUserBody, UserV0
from containers import Container
from common.auth import CurrentUser, get_current_user
from typing import Annotated
from common.auth import get_admin_user

router = APIRouter(prefix="/users")  # ✅ prefix 설정

@router.post("")
@inject
async def create_user(
    user_create: UserCreateDTO,
    user_service: UserService = Depends(Provide[Container.user_service])
):
    user: User = user_service.create_user(
        name=user_create.name,
        email=user_create.email,
        password=user_create.password,
        memo=user_create.memo,
    )
    return user


@router.get("/{user_id}")
@inject
async def get_user_by_id(
    user_id: str,
    user_service: UserService = Depends(Provide[Container.user_service])
):
    user: User = user_service.get_user_by_id(user_id)
    return user


@router.get("/email/{email}")
@inject
async def get_user_by_email(
    email: str,
    user_service: UserService = Depends(Provide[Container.user_service])
):
    user: User = user_service.get_user_by_email(email)
    return user


@router.put("/{user_id}")
@inject
async def update_user(
    user_id: str,
    user_update: UserUpdateDTO,
    user_service: UserService = Depends(Provide[Container.user_service])
):
    updated_user: User = user_service.update_user(
        user_id=user_id,
        name=user_update.name,
        password=user_update.password,
        memo=user_update.memo
    )
    return updated_user


@router.get("")
@inject
def get_users(
    page: int = Query(1, ge=1), 
    items_per_page: int = Query(10, ge=1), 
    current_user: CurrentUser = Depends(get_admin_user),  # 관리자 권한 확인
    user_service: UserService = Depends(Provide[Container.user_service]),
) -> GetUserResponse:
    total_count, users = user_service.get_users(page, items_per_page)
    return {
        "total_count": total_count,
        "page": page,
        "users": [user.dict() for user in users],
    }


@router.delete("", status_code=204)
@inject
def delete_user(
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    user_service: UserService = Depends(Provide[Container.user_service]),
):
    user_service.delete_user(current_user.id)


@router.post("/login", response_model=None)
@inject
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    user_service: UserService = Depends(Provide[Container.user_service])
):
    access_token = user_service.login(
        email=form_data.username, 
        password=form_data.password
    )
    return {"access_token": access_token, "token_type": "bearer"}


@router.put("/me", response_model=UserV0)
@inject
def update_current_user(
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    body: UpdateUserBody,
    user_service: UserService = Depends(Provide[Container.user_service]),
):
    user = user_service.update_user(
        user_id=current_user.id,
        name=body.name,
        password=body.password,
    )
    return user
