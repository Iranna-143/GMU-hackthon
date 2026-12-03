
import unittest

from recommendation_engine import generate_recommendations


class TestRecommendationEngine(unittest.TestCase):

    def generate(self, crop, stage, language="en", **kwargs):
        return generate_recommendations(
            crop=crop,
            growth_stage=stage,
            language=language,
            **kwargs
        )

    def test_all_four_supported_crops(self):
        crops = [
            "tomato",
            "chilli",
            "brinjal",
            "groundnut",
        ]

        for crop in crops:
            with self.subTest(crop=crop):
                result = self.generate(
                    crop,
                    "vegetative",
                    soil_n=40,
                    soil_p=30,
                    soil_k=35,
                    temperature=29,
                    humidity=50,
                )

                self.assertIn("recommendations", result)
                self.assertGreater(
                    len(result["recommendations"]), 0
                )

    def test_english_recommendations(self):
        result = self.generate(
            "tomato",
            "flowering",
            language="en",
        )

        first = result["recommendations"][0]

        self.assertIn("Monitor crop health", first["title"])
        self.assertIsInstance(first["reason"], str)

    def test_kannada_recommendations(self):
        result = self.generate(
            "tomato",
            "flowering",
            language="kn",
        )

        first = result["recommendations"][0]

        self.assertIn("ಬೆಳೆಯ ಆರೋಗ್ಯ", first["title"])

    def test_groundnut_pegging_guidance(self):
        result = self.generate(
            "groundnut",
            "pegging",
            language="en",
        )

        self.assertTrue(
            any(
                "pegging" in item["reason"].lower()
                for item in result["recommendations"]
            )
        )

    def test_missing_soil_nutrient_values(self):
        result = self.generate(
            "tomato",
            "vegetative",
            soil_n=None,
            soil_p=40,
            soil_k=50,
        )

        self.assertTrue(
            any(
                item["title"] == "Get a soil test"
                for item in result["recommendations"]
            )
        )

    def test_high_temperature_and_humidity(self):
        result = self.generate(
            "tomato",
            "flowering",
            temperature=36,
            humidity=85,
            soil_n=40,
            soil_p=40,
            soil_k=50,
        )

        titles = [
            item["title"]
            for item in result["recommendations"]
        ]

        self.assertTrue(
            any("moisture-related" in title.lower()
                for title in titles)
        )

        self.assertTrue(
            any("heat" in title.lower()
                for title in titles)
        )

        self.assertTrue(result["needs_expert_review"])

    def test_normal_weather_does_not_trigger_weather_warnings(self):
        result = self.generate(
            "tomato",
            "flowering",
            temperature=29,
            humidity=43,
            soil_n=40,
            soil_p=40,
            soil_k=50,
        )

        titles = [
            item["title"]
            for item in result["recommendations"]
        ]

        self.assertFalse(
            any("moisture-related" in title.lower()
                for title in titles)
        )

        self.assertFalse(
            any("heat" in title.lower()
                for title in titles)
        )

        self.assertFalse(result["needs_expert_review"])

    def test_invalid_crop_is_rejected(self):
        with self.assertRaises(ValueError):
            self.generate(
                "wheat",
                "vegetative",
            )

    def test_invalid_language_is_rejected(self):
        with self.assertRaises(ValueError):
            self.generate(
                "tomato",
                "vegetative",
                language="hi",
            )

    def test_recommendation_response_structure(self):
        result = self.generate(
            "brinjal",
            "fruiting",
            language="en",
        )

        self.assertIn("recommendations", result)
        self.assertIn("needs_expert_review", result)

        for item in result["recommendations"]:
            self.assertIn(
                item["priority"],
                ["high", "medium", "low"],
            )
            self.assertIsInstance(item["title"], str)
            self.assertIsInstance(item["reason"], str)


if __name__ == "__main__":
    unittest.main(verbosity=2)
