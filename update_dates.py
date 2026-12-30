
import re
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path

tz = ZoneInfo("Europe/Kyiv")
now = datetime.now(tz)

# Реальное текущее время Киева
upload = now.isoformat(timespec="seconds")
start = upload
date_published = upload

# Видимая дата
visible_date = now.strftime("%d-%m-%Y, %H:%M")

for path in Path(".").rglob("*"):
    if path.suffix.lower() not in (".html", ".htm"):
        continue

    content = path.read_text(encoding="utf-8")

    if '"@type": "VideoObject"' not in content:
        continue

    content = re.sub(
        r'"uploadDate"\s*:\s*"[^"]+"',
        f'"uploadDate": "{upload}"', content
    )

    content = re.sub(
        r'"startDate"\s*:\s*"[^"]+"',
        f'"startDate": "{start}"', content
    )

    # endDate не изменяем

    content = re.sub(
        r'"datePublished"\s*:\s*"[^"]+"',
        f'"datePublished": "{date_published}"', content
    )

    content = re.sub(
        r'(<div class="sh9">\s*Добавлен:\s*)\d{2}-\d{2}-\d{4},\s*\d{2}:\d{2}',
        lambda m: m.group(1) + visible_date,
        content
    )

    content = re.sub(
        r'(<time\b[^>]*itemprop="datePublished"[^>]*datetime=")[^"]+(")',
        lambda m: m.group(1) + date_published + m.group(2),
        content
    )

    content = re.sub(
        r'(<time\b[^>]*itemprop="datePublished"[^>]*datetime="[^"]+"[^>]*>).*?(</time>)',
        lambda m: m.group(1) + visible_date + m.group(2),
        content,
        flags=re.DOTALL
    )

    path.write_text(content, encoding="utf-8")
    print("Updated:", path)