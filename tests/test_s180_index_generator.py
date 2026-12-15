import tempfile
import unittest
from pathlib import Path

from tools.s180_index.generate_configs import (
    RegistryError,
    generate_configs,
    load_registry,
    validate_registry,
)


def make_registry():
    return {
        "schema_version": "s180.index-architecture/v0.1",
        "record_id": "TEST",
        "canonical_host": {"repository": "Quadruple-Multilevel-projection-project/WANGA-LAB"},
        "master_index": {"id": "S180-MASTER", "github_repository_slug": None},
        "spaces": [
            {
                "id": "S180-MASTER", "key": "MASTER", "kind": "umbrella",
                "status": "PROPOSED_REPOSITORY_NOT_CREATED",
                "purpose": "Global index", "local_files": ["README.md"],
                "cross_links": ["L", "Q", "S", "M"],
                "github_repository_slug": None,
            },
            *[
                {
                    "id": key, "key": key, "kind": "domain",
                    "status": "PROPOSED_REPOSITORY_NOT_CREATED",
                    "purpose": "Domain index", "local_files": [
                        "README.md", "SOURCE_REGISTER.md", "GLOSSARY.md",
                        "FORMAL_OBJECTS.md", "RELATIONS.md",
                        "OPEN_QUESTIONS.md", "TESTS/"
                    ],
                    "cross_links": ["S180-MASTER"],
                    "github_repository_slug": f"semantic-180-{key.lower()}",
                }
                for key in ("L", "Q", "S", "M")
            ],
        ],
        "four_horsemen_workflow": {
            "command_names": [],
            "stages": [{"id": key} for key in ("GSTACK", "PSTACK", "MSTACK", "ASTACK")],
        },
        "domain_repository_layout": [
            "README.md", "SOURCE_REGISTER.md", "GLOSSARY.md",
            "FORMAL_OBJECTS.md", "RELATIONS.md", "OPEN_QUESTIONS.md", "TESTS/"
        ],
        "workers": [],
        "configuration_authoring": {"method": "WANGA Skill Forge — agent-configurator"},
        "plugin_creator_packaging": {"tool": "Plugin Creator", "status": "NOT_CREATED"},
        "generation": {"output_state": "STAGING_CONFIG_ONLY"},
        "governance": {
            "automatic_repository_creation": False,
            "automatic_main_merge": False,
            "automatic_publication": False,
        },
        "common_contracts": {},
        "source_register": [],
        "expansion_rings": [],
    }


class IndexGeneratorTests(unittest.TestCase):
    def test_five_unique_space_configs(self):
        configs = generate_configs(make_registry())
        self.assertEqual(
            set(configs),
            {"S180-MASTER.json", "L.json", "Q.json", "S.json", "M.json"},
        )

    def test_master_contains_all_domain_ids(self):
        configs = generate_configs(make_registry())
        self.assertEqual(
            configs["S180-MASTER.json"]["domain_space_ids"],
            ["L", "Q", "S", "M"],
        )

    def test_domain_configs_do_not_claim_repository_creation(self):
        configs = generate_configs(make_registry())
        for name, config in configs.items():
            self.assertFalse(config["creation_or_deployment_performed"])
            self.assertEqual(config["generated_state"], "STAGING_CONFIG_ONLY")

    def test_unknown_or_unapproved_master_slug_is_not_invented(self):
        registry = make_registry()
        validate_registry(registry)
        registry["spaces"][0]["github_repository_slug"] = "made-up"
        with self.assertRaises(RegistryError):
            validate_registry(registry)

    def test_configs_include_skill_forge_and_plugin_creator_boundaries(self):
        configs = generate_configs(make_registry())
        for config in configs.values():
            self.assertEqual(config["configuration_authoring"]["method"], "WANGA Skill Forge — agent-configurator")
            self.assertEqual(config["plugin_creator_packaging"]["status"], "NOT_CREATED")

    def test_tool_commands_must_remain_unset(self):
        registry = make_registry()
        registry["four_horsemen_workflow"]["command_names"] = ["gstack"]
        with self.assertRaises(RegistryError):
            validate_registry(registry)


if __name__ == "__main__":
    unittest.main()
