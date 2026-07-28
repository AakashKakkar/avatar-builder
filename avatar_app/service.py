"""Validation and rendering for avatar payloads."""

import re

from avatar import (
    AccessoryType,
    Avatar,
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
from avatar_app.catalog import available_options


PART_ENUMS = {
    "style": AvatarStyle,
    "clothing": ClothingType,
    "facial_hair": FacialHairType,
    "eyes": EyeType,
    "eyebrows": EyebrowType,
    "mouth": MouthType,
    "nose": NoseType,
    "accessory": AccessoryType,
    "necklace": NecklaceAccessory,
}

HEX_COLOR = re.compile(r"#[0-9a-fA-F]{6}\Z")


def _part(field, enum_class, value):
    if value == "":
        return ""
    if not isinstance(value, str) or value not in available_options()[field]:
        raise ValueError(f"Unknown {field} part: {value!r}")
    return enum_class(value)


def render_avatar(payload):
    """Validate a JSON-compatible payload and render it as an SVG string."""
    if not isinstance(payload, dict):
        raise ValueError("The avatar payload must be a JSON object")

    top_kind = payload.get("top_kind", "hair")
    if top_kind not in {"hair", "hat"}:
        raise ValueError("top_kind must be either 'hair' or 'hat'")
    top_class = HairType if top_kind == "hair" else HatType
    top = _part(top_kind, top_class, payload.get("top", ""))

    skin_color = payload.get("skin_color", "#EDC092")
    if not isinstance(skin_color, str) or not HEX_COLOR.fullmatch(skin_color):
        raise ValueError("skin_color must be a six-digit hex color such as #EDC092")

    parts = {
        name: _part(name, enum_class, payload.get(name, ""))
        for name, enum_class in PART_ENUMS.items()
    }

    return Avatar(
        style=parts["style"] or AvatarStyle.TRANSPARENT,
        top=top,
        clothing=parts["clothing"],
        facial_hair=parts["facial_hair"],
        eyes=parts["eyes"],
        eyebrows=parts["eyebrows"],
        mouth=parts["mouth"],
        nose=parts["nose"],
        accessory=parts["accessory"],
        necklace_accessory=parts["necklace"],
        skin_color=skin_color,
    ).render()
