import requests

def send(config: dict, title: str, text: str) -> bool:
    try:
        url = config.get("webhook", "")
        data = {"msgtype": "markdown", "markdown": {"content": f"## {title}\n{text}"}}
        resp = requests.post(url, json=data, timeout=5)
        return resp.status_code == 200
    except Exception as e:
        print(f"[WeChat] 发送失败: {e}")
        return False
