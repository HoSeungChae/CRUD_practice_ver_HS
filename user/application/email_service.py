import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from config import get_settings

settings = get_settings()

class EmailService:
    def send_email(
        self,
        receiver_email: str,
    ):
        sender_email = "dexter.haan@gmail.com"
        password = settings.email_password

        print(f"📨 [EmailService] 이메일 발송 시도 중 → 받는 사람: {receiver_email}")  # ✅ 로그 추가

        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = receiver_email
        message["Subject"] = "회원 가입을 환영합니다."

        body = "TIL 서비스를 이용해주셔서 감사합니다."
        message.attach(MIMEText(body, "plain"))

        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                server.login(sender_email, password)
                server.send_message(message)
            print("✅ [EmailService] 이메일 전송 성공")  # ✅ 성공 로그
        except Exception as e:
            print(f"❌ [EmailService] 이메일 전송 실패: {e}")  # ✅ 예외 발생 시 로그
