from PIL import Image, ImageOps
from io import BytesIO


MAX_IMAGE_SIZE = 1600
JPEG_QUALITY = 80


def validate_image(image_bytes: bytes):
    """
    Check whether the uploaded file is a valid image.
    """
    try:
        image = Image.open(BytesIO(image_bytes))
        image.verify()
        return True

    except Exception:
        return False


def optimize_image(image_bytes: bytes):
    """
    Resize and compress an uploaded image before sending it to Gemini.

    Returns:
        Optimized image bytes
        MIME type
    """

    try:
        image = Image.open(BytesIO(image_bytes))

        # Correct image orientation using EXIF metadata.
        image = ImageOps.exif_transpose(image)

        # Resize large images while preserving aspect ratio.
        image.thumbnail(
            (MAX_IMAGE_SIZE, MAX_IMAGE_SIZE),
            Image.Resampling.LANCZOS
        )

        # Convert to RGB because JPEG does not support transparency.
        if image.mode != "RGB":
            if image.mode in ("RGBA", "LA"):
                background = Image.new("RGB", image.size, "white")

                if image.mode == "RGBA":
                    background.paste(image, mask=image.getchannel("A"))
                else:
                    background.paste(
                        image.convert("RGBA"),
                        mask=image.convert("RGBA").getchannel("A")
                    )

                image = background

            else:
                image = image.convert("RGB")

        # Compress the image as JPEG.
        output = BytesIO()

        image.save(
            output,
            format="JPEG",
            quality=JPEG_QUALITY,
            optimize=True
        )

        optimized_bytes = output.getvalue()

        # Avoid replacing a smaller original with a larger JPEG.
        if len(optimized_bytes) >= len(image_bytes):
            return image_bytes, Image.open(
                BytesIO(image_bytes)
            ).get_format_mimetype() or "image/jpeg"

        return optimized_bytes, "image/jpeg"

    except Exception as exc:
        raise ValueError(
            f"Image optimization failed: {str(exc)}"
        )