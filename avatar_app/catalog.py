"""Discover renderable avatar parts from the bundled enum and SVG catalog."""

from functools import lru_cache
from pathlib import Path

from avatar import (
    AccessoryType,
    AvatarStyle,
    ClothingType,
    EyeType,
    EyebrowType,
    FacialHairType,
    HairType,
    HatType,
    MouthType,
    NecklaceAccessory,
    NoseType,
)


AVATAR_PACKAGE = Path(__file__).resolve().parents[1] / "avatar"

ENUMS = {
    "style": AvatarStyle,
    "hair": HairType,
    "hat": HatType,
    "clothing": ClothingType,
    "facial_hair": FacialHairType,
    "eyes": EyeType,
    "eyebrows": EyebrowType,
    "mouth": MouthType,
    "nose": NoseType,
    "accessory": AccessoryType,
    "necklace": NecklaceAccessory,
}

DEFAULT_AVATAR = {
    "style": "MALE_CUSTOM_STYLE_5",
    "top_kind": "hair",
    "top": "MALE_CUSTOM_HAIR_187",
    "clothing": "MALE_CUSTOM_CLOTH_63",
    "facial_hair": "",
    "eyes": "MALE_DEFAULT_EYE_2",
    "eyebrows": "MALE_CUSTOM_EYEBROWS_37",
    "mouth": "MALE_CUSTOM_MOUTH_63",
    "nose": "MALE_DEFAULT_NOSE_2",
    "accessory": "",
    "necklace": "",
    "skin_color": "#EDC092",
}


def _asset_path(enum_class, value):
    return AVATAR_PACKAGE / enum_class.__path__ / f"{value}.svg"


@lru_cache(maxsize=1)
def available_options():
    """Return only parts with a corresponding SVG on disk."""
    result = {}
    for field, enum_class in ENUMS.items():
        values = [""]
        values.extend(
            item.value
            for item in enum_class
            if item.value and _asset_path(enum_class, item.value).is_file()
        )
        result[field] = values
    return result


def catalog_response():
    options = available_options()
    return {
        "options": options,
        "defaults": DEFAULT_AVATAR,
        "counts": {field: len(values) - 1 for field, values in options.items()},
        "version": 1,
    }
