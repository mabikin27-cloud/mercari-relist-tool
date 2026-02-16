"""
メルカリ再出品通知ツールのエントリポイント。
スプレッドシートからデータを取得し、今日が再出品日の商品があれば LINE に通知する。
"""

from line_notify import send_relist_notification
from logic import get_items_due_today
from sheets import get_all_rows


def main() -> None:
    rows = get_all_rows()
    due_today = get_items_due_today(rows)
    if not due_today:
        print("今日の再出品対象はありません")
        return
    if send_relist_notification(due_today):
        print("通知を送信しました")
    else:
        print("送信に失敗しました")


if __name__ == "__main__":
    main()
