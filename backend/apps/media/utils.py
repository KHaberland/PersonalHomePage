"""
Утилиты для работы с медиа: генерация thumbnails.
"""

import io
import re

from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from PIL import Image

THUMBNAIL_SIZES = [
    (400, 400),  # small
    (800, 800),  # medium
    (1200, 1200),  # large
]

# CKEditor stores relative media paths; Next.js host cannot serve them.
_MEDIA_ATTR_RE = re.compile(
    r'\b(?P<attr>src|href)=(?P<quote>["\'])(?P<path>/?media/[^"\']+)(?P=quote)',
    re.IGNORECASE,
)


def absolutize_media_urls_in_html(html: str, request=None) -> str:
    """Rewrite src/href="/media/..." to absolute URLs using the request host."""
    if not html or not request or "media" not in html:
        return html or ""

    origin = request.build_absolute_uri("/").rstrip("/")

    def _replace(match: re.Match) -> str:
        path = match.group("path")
        if path.startswith(("http://", "https://", "data:")):
            return match.group(0)
        normalized = path if path.startswith("/") else f"/{path}"
        return (
            f'{match.group("attr")}={match.group("quote")}'
            f"{origin}{normalized}{match.group('quote')}"
        )

    return _MEDIA_ATTR_RE.sub(_replace, html)


def generate_thumbnails(
    image_file,
    base_path: str,
) -> dict[str, str]:
    """
    Генерирует thumbnails для изображения.
    Возвращает словарь {size_name: url}.
    """
    results = {}
    try:
        with Image.open(image_file) as img:
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
            unique_name = base_path.replace("/", "_").replace("\\", "_")
            ext = ".jpg"

            for width, height in THUMBNAIL_SIZES:
                size_name = f"{width}x{height}"
                thumb = img.copy()
                thumb.thumbnail((width, height), Image.Resampling.LANCZOS)

                buffer = io.BytesIO()
                thumb.save(buffer, "JPEG", quality=85)
                buffer.seek(0)

                thumb_path = f"thumbnails/{unique_name}_{size_name}{ext}"
                saved_path = default_storage.save(
                    thumb_path, ContentFile(buffer.read())
                )
                results[size_name] = default_storage.url(saved_path)

            return results
    except Exception as e:
        return {"error": str(e)}
