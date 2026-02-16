"""
設定の読み込みと定数管理。
.env から環境変数を読み込み、他モジュールから参照できる形で提供する。
"""

import os

from dotenv import load_dotenv

load_dotenv()

# Google スプレッドシートID（.env の SPREADSHEET_ID で指定）
SPREADSHEET_ID = os.environ.get("SPREADSHEET_ID")

# 読み取るシート名（未設定時は "Sheet1"）
SHEET_NAME = os.environ.get("SHEET_NAME", "Sheet1")

# サービスアカウント鍵JSONのパス（.env の GOOGLE_APPLICATION_CREDENTIALS で指定）
GOOGLE_APPLICATION_CREDENTIALS = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS")


def get_line_channel_access_token() -> str | None:
    """LINE Messaging API のチャネルアクセストークンを返す。未設定時は None。"""
    return os.environ.get("LINE_CHANNEL_ACCESS_TOKEN")


def get_line_user_id() -> str | None:
    """LINE 送信先のユーザーIDを返す。未設定時は None。"""
    return os.environ.get("LINE_USER_ID")
