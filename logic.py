"""
再出品日の判定ロジック。
スプレッドシート由来のデータを受け取り、今日が再出品日の行だけを抽出し、
商品名とURLを含むデータ構造で返す。
"""

import re
from datetime import date, datetime, timedelta

RELIST_DATE_HEADER = "次回再出品日"
PRODUCT_NAME_HEADER = "商品名"
URL_HEADER = "商品URL"


def _find_column_index(header_row: list, name: str) -> int | None:
    """ヘッダー行から指定名の列インデックスを返す。見つからなければ None。"""
    for i, cell in enumerate(header_row):
        if cell and str(cell).strip() == name:
            return i
    return None


def _parse_date(value) -> date | None:
    """
    セル値を date に変換する。
    対応: YYYY/MM/DD, YYYY-MM-DD, スプレッドシートの日付シリアル値（数値）。
    変換できない場合は None。
    """
    if value is None or (isinstance(value, str) and not value.strip()):
        return None
    if isinstance(value, (int, float)):
        try:
            base = date(1899, 12, 30)
            return base + timedelta(days=int(value))
        except (OverflowError, ValueError):
            return None
    s = str(value).strip()
    # YYYY/MM/DD または YYYY-MM-DD（0埋め）
    for fmt in ("%Y/%m/%d", "%Y-%m-%d"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    # YYYY/M/D など 1〜2桁の月・日（年あり）
    match = re.match(r"^(\d{4})[/\-](\d{1,2})[/\-](\d{1,2})$", s)
    if match:
        try:
            y, m, d = int(match.group(1)), int(match.group(2)), int(match.group(3))
            return date(y, m, d)
        except ValueError:
            pass
    # M/D または MM/DD（年なし）→ 今年の日付として解釈
    match = re.match(r"^(\d{1,2})[/\-](\d{1,2})$", s)
    if match:
        try:
            m, d = int(match.group(1)), int(match.group(2))
            current_year = date.today().year
            return date(current_year, m, d)
        except ValueError:
            pass
    return None


def _cell(row: list, index: int | None) -> str:
    """行からインデックスでセル値を取得。無効な場合は空文字。"""
    if index is None or index >= len(row):
        return ""
    v = row[index]
    return "" if v is None else str(v).strip()


def get_items_due_today(rows: list[list]) -> list[dict[str, str]]:
    """
    今日が再出品日である行を抽出し、商品名とURLを含む辞書のリストで返す。

    Args:
        rows: スプレッドシートから取得した全行（1行目はヘッダー想定）。

    Returns:
        各要素は {"商品名": str, "URL": str}。
        ヘッダーが無い・再出品日列が無い場合は空リスト。
    """
    if not rows:
        return []
    header = rows[0]
    date_col = _find_column_index(header, RELIST_DATE_HEADER)
    if date_col is None:
        return []
    name_col = _find_column_index(header, PRODUCT_NAME_HEADER)
    url_col = _find_column_index(header, URL_HEADER)

    today = date.today()
    result = []
    for row in rows[1:]:
        if date_col >= len(row):
            continue
        cell_date = _parse_date(row[date_col])
        if cell_date is not None and cell_date == today:
            result.append({
                "商品名": _cell(row, name_col),
                "URL": _cell(row, url_col),
            })
    return result
