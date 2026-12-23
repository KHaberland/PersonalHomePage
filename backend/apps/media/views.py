from rest_framework import status
from rest_framework.parsers import MultiPartParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from .utils import generate_thumbnails

ALLOWED_IMAGE_TYPES = {"image/jpeg", "image/png", "image/gif", "image/webp"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


class UploadView(APIView):
    """
    POST /api/upload/ - Загрузка изображений для админки.
    Требует JWT-аутентификации.
    """

    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser]

    def post(self, request: Request) -> Response:
        file = request.FILES.get("file")
        if not file:
            return Response(
                {"error": "No file provided. Use form field 'file'."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if file.content_type not in ALLOWED_IMAGE_TYPES:
            allowed = ", ".join(ALLOWED_IMAGE_TYPES)
            return Response(
                {"error": f"Invalid file type. Allowed: {allowed}"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if file.size > MAX_FILE_SIZE:
            max_mb = MAX_FILE_SIZE // (1024 * 1024)
            return Response(
                {"error": f"File too large. Max size: {max_mb} MB"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        folder = request.data.get("folder", "uploads")
        path = f"{folder}/{file.name}"

        try:
            from django.core.files.storage import default_storage

            saved_path = default_storage.save(path, file)
            url = default_storage.url(saved_path)

            file.seek(0)
            thumbnails = generate_thumbnails(file, saved_path)

            return Response(
                {
                    "url": url,
                    "path": saved_path,
                    "thumbnails": thumbnails,
                },
                status=status.HTTP_201_CREATED,
            )
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
