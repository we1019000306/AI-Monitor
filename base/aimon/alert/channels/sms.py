import requests

def send(config: dict, phone: str, message: str) -> bool:
    try:
        url = config.get("api_url", "")
        data = {"phone": phone, "message": message, "api_key": config.get("api_key", "")}
        resp = requests.post(url, json=data, timeout=5)
        return resp.status_code == 200
    except Exception as e:
        print(f"[SMS] 发送失败: {e}")
        return False
