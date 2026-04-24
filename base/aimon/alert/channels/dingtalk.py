import requests, json, time, hmac, hashlib, base64, urllib.parse

def send(config: dict, title: str, text: str) -> bool:
    try:
        url = config.get("webhook", "")
        secret = config.get("secret", "")
        if secret:
            ts = str(round(time.time() * 1000))
            sign = base64.b64encode(hmac.new(secret.encode(), f"{ts}\n{secret}".encode(), hashlib.sha256).digest()).decode()
            url = f"{url}&timestamp={ts}&sign={urllib.parse.quote(sign)}"
        data = {"msgtype": "markdown", "markdown": {"title": title, "text": text}}
        resp = requests.post(url, json=data, timeout=5)
        return resp.status_code == 200
    except Exception as e:
        print(f"[DingTalk] 发送失败: {e}")
        return False
