import json, pathlib, unittest
from jsonschema import Draft202012Validator, FormatChecker

ROOT = pathlib.Path(__file__).parent.parent
SCHEMA = json.loads((ROOT / "schema/complaint.schema.json").read_text())
V = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


class TestSchema(unittest.TestCase):
    def test_schema_is_valid(self):
        Draft202012Validator.check_schema(SCHEMA)

    def test_examples_validate(self):
        for p in (ROOT / "examples").glob("*.json"):
            with self.subTest(p.name):
                V.validate(json.loads(p.read_text()))

    def test_bad_pincode_rejected(self):
        bad = json.loads((ROOT / "examples/streetlight.json").read_text())
        bad["location"]["pincode"] = "056010"
        self.assertFalse(V.is_valid(bad))

    def test_every_category_has_a_department(self):
        cats = json.loads((ROOT / "schema/categories.json").read_text())
        self.assertEqual(set(cats), set(SCHEMA["properties"]["category"]["enum"]))


if __name__ == "__main__":
    unittest.main()
