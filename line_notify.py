"""
LINE Messaging API でメッセージを送信する。
logic から渡された再出品対象データを受け取り、所定フォーマットで組み立てて送信する。
"""

import requests

import config

MESSAGING_API_URL = "https://api.line.me/v2/bot/message/push"


def _send_message(text: str) -> bool:
    """テキストを LINE に送信する。成功で True、失敗で False。"""
    token = config.get_line_channel_access_token()
    user_id = config.get_line_user_id()
    if not token or not user_id:
        return False
    user_id = user_id.strip()
    if not (user_id.startswith("U") and len(user_id) == 33 and user_id[1:].isalnum()):
        return False

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    payload = {"to": user_id, "messages": [{"type": "text", "text": text}]}

    try:
        response = requests.post(
            MESSAGING_API_URL, headers=headers, json=payload, timeout=10
        )
        return response.status_code == 200
    except requests.RequestException:
        return False


def send_relist_notification(items: list[dict[str, str]]) -> bool:
    """
    logic から渡された再出品対象のリストを受け取り、
    所定フォーマットでメッセージを組み立てて LINE に送信する。

    各要素は {"商品名": str, "URL": str} を想定。
    判定ロジックは行わない。

    Returns:
        送信成功なら True、失敗なら False。
    """
    lines = ["📦 今日の再出品対象", ""]
    for item in items:
        lines.append(f"・{item.get('商品名', '')}")
        lines.append(item.get("URL", ""))
        lines.append("")
    text = "\n".join(lines).rstrip()
    return _send_message(text)
