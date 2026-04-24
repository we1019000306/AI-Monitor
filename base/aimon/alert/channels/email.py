import smtplib
from email.mime.text import MIMEText

def send(config: dict, subject: str, body: str) -> bool:
    try:
        msg = MIMEText(body, "html", "utf-8")
        msg["Subject"] = subject
        msg["From"] = config.get("sender", "")
        msg["To"] = config.get("to", "")
        with smtplib.SMTP_SSL(config.get("host", ""), config.get("port", 465)) as srv:
            srv.login(config["sender"], config["password"])
            srv.sendmail(config["sender"], [config["to"]], msg.as_string())
        return True
    except Exception as e:
        print(f"[Email] 发送失败: {e}")
        return False
