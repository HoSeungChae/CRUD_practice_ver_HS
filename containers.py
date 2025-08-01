from ulid import ULID
from utils.crypto import Crypto
from user.application.send_welcome_email_task import SendWelcomeEmailTask
from dependency_injector import containers, providers
from user.application.user_service import UserService
from user.infra.repository.user_repo import UserRepository
from note.application.note_service import NoteService
from note.infra.repository.note_repo import NoteRepository
from user.application.email_service import EmailService


class Container(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(
        packages=["user"],
    )

    # ✅ 먼저 의존성
    user_repo = providers.Factory(UserRepository)
    email_service = providers.Factory(EmailService)

    note_repo = providers.Factory(NoteRepository)

    # ✅ 그 다음 서비스
    ulid = providers.Factory(ULID)
    crypto = providers.Factory(Crypto)
    send_welcome_email_task = providers.Factory(SendWelcomeEmailTask)
    user_service = providers.Factory(
        UserService,
        user_repo=user_repo,
        ulid=ulid,
        crypto=crypto,
        send_welcome_email_task= send_welcome_email_task,
    )

    note_service = providers.Factory(
        NoteService,
        note_repo=note_repo,
    )

    