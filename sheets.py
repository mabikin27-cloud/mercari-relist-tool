"""
Google Sheets API でスプレッドシートを読み取る。
サービスアカウント認証でシートの全行を取得する。
"""

from google.oauth2 import service_account
from googleapiclient.discovery import build

import config

SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly"]


def get_credentials():
    """設定されたサービスアカウント鍵から認証情報を返す。"""
    path = config.GOOGLE_APPLICATION_CREDENTIALS
    if not path:
        raise ValueError("GOOGLE_APPLICATION_CREDENTIALS が設定されていません")
    return service_account.Credentials.from_service_account_file(path, scopes=SCOPES)


def get_all_rows() -> list[list]:
    """
    スプレッドシートの指定シートの全行を取得する。

    config.SPREADSHEET_ID と config.SHEET_NAME を使用する。
    空のシートの場合は空リストを返す。

    Returns:
        行のリスト。各行はセル値のリスト。例: [["列1", "列2"], ["a", "b"]]
    """
    if not config.SPREADSHEET_ID:
        raise ValueError("SPREADSHEET_ID が設定されていません")

    creds = get_credentials()
    service = build("sheets", "v4", credentials=creds)
    sheet = service.spreadsheets()

    result = (
        sheet.values()
        .get(spreadsheetId=config.SPREADSHEET_ID, range=config.SHEET_NAME)
        .execute()
    )
    values = result.get("values", [])
    return values
