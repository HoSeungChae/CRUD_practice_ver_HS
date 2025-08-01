# user/application/user_service.py

from ulid import ULID
from dependency_injector.wiring import inject
from fastapi import HTTPException, status
from datetime import datetime
from user.domain.user import User
from user.domain.repository.user_repo import IUserRepository
from utils.crypto import Crypto
from common.auth import Role, create_access_token
from user.application.send_welcome_email_task import SendWelcomeEmailTask  # ✅ 굵은 추가
from user.application.email_service import EmailService
import jwt


class UserService:
    @inject
    def __init__(
        self,
        user_repo: IUserRepository,
        email_service: EmailService,  # ✅ 추가
        ulid: ULID,
        crypto: Crypto,
        send_welcome_email_task: SendWelcomeEmailTask,  # ✅ 굵은 추가
    ):
        self.user_repo = user_repo
        self.email_service = email_service  # ✅ 이 줄 꼭 추가!!
        self.ulid = ulid
        self.crypto = crypto
        self.send_welcome_email_task = send_welcome_email_task  # ✅ 굵은 추가

    def create_user(
        self,
        name: str,
        email: str,
        password: str,
        memo: str | None = None
    ) -> User:
        try:
            existing_user = self.user_repo.find_by_email(email)
            if existing_user:
                raise HTTPException(status_code=422, detail="User already exists")
        except HTTPException as e:
            if e.status_code != 422:
                raise e

        now = datetime.now()
        user = User(
            id=str(self.ulid.generate()),
            name=name,
            email=email,
            password=self.crypto.encrypt(password),
            memo=memo,
            created_at=now,
            updated_at=now
        )

        self.user_repo.save(user)
        # ✅ 추가: 이메일 직접 보내기
        self.email_service.send_email(user.email)

        # ✅ 변경: 직접 실행 → 비동기 태스크 실행 방식으로 변경
        self.send_welcome_email_task.delay(user.email)

        return user

    def update_user(
        self,
        user_id: str,
        name: str | None = None,
        password: str | None = None,
        memo: str | None = None
    ) -> User:
        user = self.user_repo.find_by_id(user_id)

        if name:
            user.name = name
        if password:
            user.password = self.crypto.encrypt(password)
        if memo is not None:
            user.memo = memo

        user.updated_at = datetime.now()
        self.user_repo.update(user)
        return user

    def get_users(self, page: int, items_per_page: int) -> tuple[int, list[User]]:
        return self.user_repo.get_users(page, items_per_page)

    def delete_user(self, user_id: str):
        self.user_repo.delete(user_id)
        
    def login(self, email: str, password: str):
        user = self.user_repo.find_by_email(email)

        if not self.crypto.verify(password, user.password):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

        access_token = create_access_token(
            payload={"user_id": user.id},
            role=Role.USER,
        )

        return access_token

    def get_user_by_email(self, email: str) -> User:
        user = self.user_repo.find_by_email(email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found by email"
            )
        return user
