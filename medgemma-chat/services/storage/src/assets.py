import uuid
from pathlib import Path
from PIL import Image
import io

from settings import settings


def _generate_asset_key(user_key: str) -> str:
    unique_id = uuid.uuid4().hex
    return f"{user_key}_{unique_id}"


def _get_asset_path(asset_key: str) -> Path:
    base_dir = Path(settings.assets_storage_dir)
    base_dir.mkdir(parents=True, exist_ok=True)
    return base_dir / f"{asset_key}.png"


def save_asset(user_key: str, image_data: bytes) -> str:
    try:
        asset_key = _generate_asset_key(user_key)
        asset_path = _get_asset_path(asset_key)

        with Image.open(io.BytesIO(image_data)) as img:
            if img.mode != "RGB":
                img = img.convert("RGB")
            img.save(asset_path, "PNG")

        return asset_key
    except Exception as e:
        raise ValueError(f"Failed to save asset: {str(e)}")


def load_asset(asset_key: str) -> Image.Image:
    try:
        asset_path = _get_asset_path(asset_key)
        if not asset_path.exists():
            raise FileNotFoundError(f"Asset not found: {asset_key}")

        return Image.open(asset_path)
    except Exception as e:
        raise ValueError(f"Failed to load asset: {str(e)}")
