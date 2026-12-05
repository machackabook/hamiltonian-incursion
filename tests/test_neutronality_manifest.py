import json
import re
import unittest
from datetime import date
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "integrations" / "neutronality" / "manifest.json"
SCHEMA_PATH = ROOT / "integrations" / "neutronality" / "manifest.schema.json"


class NeutronalityManifestTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(
            cls.schema,
            format_checker=FormatChecker(),
        )

    def test_manifest_conforms_to_the_complete_json_schema(self):
        errors = sorted(
            self.validator.iter_errors(self.manifest),
            key=lambda error: list(error.absolute_path),
        )
        self.assertEqual(
            errors,
            [],
            "\n".join(error.message for error in errors),
        )

    def test_manifest_is_valid_json_and_has_exact_top_level_contract(self):
        self.assertEqual(self.manifest["schema"], "neutronality.integration.v1")
        self.assertEqual(set(self.manifest), set(self.schema["required"]))
        self.assertFalse(self.schema["additionalProperties"])

    def test_repository_identity_and_canonical_owners_are_pinned(self):
        self.assertEqual(self.manifest["repository"], "machackabook/hamiltonian-incursion")
        self.assertEqual(
            self.manifest["canonical_runtime"],
            "Azazeleous/CRYPTIC:integrations/neutronality",
        )
        self.assertEqual(
            self.manifest["symbolic_codec"],
            "machackabook/ideal-enigma:integrations/neutronality",
        )
        self.assertEqual(self.manifest["role"], "hamiltonian-geometry")

    def test_event_contract_is_unique_and_well_formed(self):
        interfaces = self.manifest["interfaces"]
        event_types = interfaces["allowed_event_types"]
        self.assertEqual(interfaces["event_schema"], "nexus.mesh.event.v1")
        self.assertTrue(event_types)
        self.assertEqual(len(event_types), len(set(event_types)))
        for event_type in event_types:
            self.assertRegex(event_type, re.compile(r"^[a-z][a-z0-9._-]{1,63}$"))

    def test_local_and_remote_network_boundaries_are_fail_closed(self):
        interfaces = self.manifest["interfaces"]
        security = self.manifest["security"]
        self.assertEqual(interfaces["local_api"], "http://127.0.0.1:8787")
        self.assertEqual(security["default_bind"], "127.0.0.1 only")
        self.assertIn("disabled by default", security["remote_access"])
        self.assertIn("TLS tunnel", security["remote_access"])
        self.assertIn("no arbitrary remote command or code execution", security["execution"])

    def test_crypto_and_encoding_claims_remain_distinct(self):
        interfaces = self.manifest["interfaces"]
        self.assertIn("AES-256-GCM", interfaces["event_transport"])
        self.assertIn("base64 is encoding, not encryption", interfaces["ingest"])
        self.assertIn("not cryptography", " ".join(self.manifest["experimental"]))

    def test_adam_gates_preserve_order(self):
        self.assertEqual(
            self.manifest["adam_gates"],
            ["OBSERVE", "PROPOSE", "VALIDATE", "PROMOTE"],
        )

    def test_manifest_declares_verification_and_human_review(self):
        verification = self.manifest["verification"]
        self.assertIn("unit tests", verification)
        self.assertIn("schema validation", verification)
        self.assertIn("manual PR review", verification)
        self.assertIn("runtime smoke test", verification)
        self.assertIn("production promotion requires review and tests", self.manifest["policy"])

    def test_creation_date_is_a_real_iso_date(self):
        date.fromisoformat(self.manifest["created_utc"])


if __name__ == "__main__":
    unittest.main()
