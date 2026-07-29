import unittest

from avatar_app.catalog import (
    available_options,
    catalog_response,
    component_combination_count,
)
from avatar_app.service import render_avatar


class AvatarServiceTests(unittest.TestCase):
    def test_default_avatar_renders_svg(self):
        payload = catalog_response()["defaults"]
        svg = render_avatar(payload)

        self.assertTrue(svg.startswith("<svg"))
        self.assertIn("</svg>", svg)
        self.assertGreater(len(svg), 10_000)

    def test_catalog_does_not_expose_missing_asset(self):
        self.assertNotIn(
            "MALE_CUSTOM_CLOTH_384",
            available_options()["clothing"],
        )

    def test_component_combination_count_matches_catalog(self):
        count = component_combination_count()

        self.assertEqual(count, 16_836_157_433_647_822_233_600)
        self.assertEqual(catalog_response()["component_combinations"], str(count))

    def test_unknown_part_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unknown mouth part"):
            render_avatar({"mouth": "NOT_A_REAL_MOUTH"})

    def test_invalid_color_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "six-digit hex color"):
            render_avatar({"skin_color": "red"})

    def test_hat_is_rendered_as_a_hat(self):
        hat = next(value for value in available_options()["hat"] if value)
        svg = render_avatar({"top_kind": "hat", "top": hat})

        self.assertTrue(svg.startswith("<svg"))


if __name__ == "__main__":
    unittest.main()
