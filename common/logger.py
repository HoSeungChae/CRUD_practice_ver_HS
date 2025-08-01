# common/logger.py
import logging
from context_vars import user_context

log_format = "%(asctime)s %(name)s %(levelname)s ::user: %(user)s :: %(message)s"

# 커스텀 포매터
class CustomFormatter(logging.Formatter):
    def format(self, record):
        if not hasattr(record, "user"):
            record.user = "Anonymous"
        return super().format(record)

# 핸들러 설정
handler = logging.StreamHandler()
handler.setFormatter(CustomFormatter(log_format))

# 로거 설정
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.addHandler(handler)

# 컨텍스트 필터
class ContextFilter(logging.Filter):
    def filter(self, record: logging.LogRecord):
        record.user = str(user_context.get())
        return True

logger.addFilter(ContextFilter())
