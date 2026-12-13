import unicodedata
from datetime import datetime, timezone, timedelta

RIYADH_TZ = timezone(timedelta(hours=3))

def normalize_arabic_text(raw_value: str) -> str:
    if not raw_value:
        return ""
    if isinstance(raw_value, bytes):
        try:
            decoded = raw_value.decode("utf-8")
        except UnicodeDecodeError:
            decoded = raw_value.decode("cp1256", errors="replace")
    else:
        decoded = raw_value
    return unicodedata.normalize("NFC", decoded.strip())

def normalize_timestamp(dt: datetime | None) -> datetime | None:
    if dt is None:
        return None
    if dt.tzinfo is None:
        return dt.replace(tzinfo=RIYADH_TZ)
    return dt.astimezone(RIYADH_TZ)
