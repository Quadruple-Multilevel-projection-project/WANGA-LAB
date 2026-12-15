#!/usr/bin/env python3
"""Generate bounded Semantic 180 index configuration files from one registry.

This generator creates local JSON configuration artifacts only. It does not
create GitHub repositories, install tools, grant permissions, deploy services,
or publish data.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

EXPECTED_SPACE_IDS = {"S180-MASTER", "L", "Q", "S", "M"}
REQUIRED_DOMAIN_FILES = {
    "README.md",
    "SOURCE_REGISTER.md",
    "GLOSSARY.md",
    "FORMAL_OBJECTS.md",
    "RELATIONS.md",
    "OPEN_QUESTIONS.md",
    "TESTS/",
}
REQUIRED_TOOLCHAINS = {"GSTACK", "PSTACK", "MSTACK", "ASTACK"}


class RegistryError(ValueError):
    """Raised when the canonical index registry is incomplete or inconsistent."""


def load_registry(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise RegistryError(f"Cannot read registry: {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise RegistryError(f"Invalid JSON registry {path}: {exc}") from exc
    validate_registry(data)
    return data


def validate_registry(registry: dict[str, Any]) -> None:
    if not isinstance(registry, dict):
        raise RegistryError("Registry root must be a JSON object.")

    for key in ("schema_version", "record_id", "canonical_host", "master_index",
                "spaces", "four_horsemen_workflow", "domain_repository_layout",
                "workers", "governance"):
        if key not in registry:
            raise RegistryError(f"Missing required top-level field: {key}")

    spaces = registry["spaces"]
    if not isinstance(spaces, list):
        raise RegistryError("'spaces' must be an array.")

    ids = [space.get("id") for space in spaces if isinstance(space, dict)]
    if len(ids) != len(spaces):
        raise RegistryError("Every space must be an object with an ID.")
    if len(ids) != len(set(ids)):
        raise RegistryError("Space IDs must be unique.")
    if set(ids) != EXPECTED_SPACE_IDS:
        raise RegistryError(
            f"Expected exactly {sorted(EXPECTED_SPACE_IDS)}, received {sorted(ids)}."
        )

    layout = set(registry["domain_repository_layout"])
    if layout != REQUIRED_DOMAIN_FILES:
        raise RegistryError("Domain repository layout differs from the approved baseline.")

    for space in spaces:
        for field in ("id", "key", "kind", "status", "purpose", "local_files", "cross_links"):
            if field not in space:
                raise RegistryError(f"Space {space.get('id')} is missing '{field}'.")
        if space["id"] == "S180-MASTER":
            if space.get("github_repository_slug") is not None:
                raise RegistryError("S180-MASTER GitHub slug must remain unset pending approval.")
        else:
            slug = space.get("github_repository_slug")
            if not isinstance(slug, str) or not slug.strip():
                raise RegistryError(f"Domain {space['id']} requires its proposed repository slug.")

    workflow = registry["four_horsemen_workflow"]
    stages = workflow.get("stages", [])
    stage_ids = {stage.get("id") for stage in stages}
    if stage_ids != REQUIRED_TOOLCHAINS:
        raise RegistryError("Four Horsemen stage IDs do not match the documented set.")

    if workflow.get("command_names") != []:
        raise RegistryError("Executable toolchain commands must remain empty until inspected.")

    governance = registry["governance"]
    if governance.get("automatic_repository_creation") is not False:
        raise RegistryError("Automatic repository creation must remain disabled.")
    if governance.get("automatic_main_merge") is not False:
        raise RegistryError("Automatic main-branch merge must remain disabled.")
    if governance.get("automatic_publication") is not False:
        raise RegistryError("Automatic publication must remain disabled.")


def generate_configs(registry: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Build one configuration per space while preserving shared provenance rules."""
    validate_registry(registry)
    output: dict[str, dict[str, Any]] = {}

    for space in registry["spaces"]:
        config = {
            "config_schema_version": registry["schema_version"],
            "config_id": f"S180-INDEX-CONFIG-{space['id']}",
            "generated_state": "STAGING_CONFIG_ONLY",
            "space": space,
            "canonical_host": registry["canonical_host"],
            "master_index": registry["master_index"],
            "shared_contracts": registry["common_contracts"],
            "four_horsemen_workflow": registry["four_horsemen_workflow"],
            "worker_roles": registry["workers"],
            "governance": registry["governance"],
            "source_register": registry["source_register"],
            "expansion_rings": registry["expansion_rings"],
            "configuration_authoring": registry["configuration_authoring"],
            "plugin_creator_packaging": registry["plugin_creator_packaging"],
            "generation": registry["generation"],
            "creation_or_deployment_performed": False,
        }

        if space["id"] == "S180-MASTER":
            config["domain_space_ids"] = ["L", "Q", "S", "M"]
        else:
            config["domain_space_ids"] = [space["id"]]
            config["sibling_spaces"] = [
                item["id"] for item in registry["spaces"]
                if item["id"] not in {"S180-MASTER", space["id"]}
            ]

        output[f"{space['id']}.json"] = config

    return output


def write_configs(registry_path: Path, output_dir: Path) -> list[Path]:
    registry = load_registry(registry_path)
    configs = generate_configs(registry)
    output_dir.mkdir(parents=True, exist_ok=True)

    written: list[Path] = []
    for filename, config in configs.items():
        destination = output_dir / filename
        destination.write_text(
            json.dumps(config, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        written.append(destination)
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--registry",
        type=Path,
        default=Path("configs/s180/repository_topology_v0_1.json"),
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("generated/s180-index-configs"),
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate the registry and report intended outputs without writing files.",
    )
    args = parser.parse_args()

    registry = load_registry(args.registry)
    configs = generate_configs(registry)
    if args.check:
        print(f"Registry valid. {len(configs)} index configs are ready; no files written.")
        for filename in sorted(configs):
            print(f"  {args.output_dir / filename}")
        return 0

    written = write_configs(args.registry, args.output_dir)
    print(f"Generated {len(written)} staging index configs:")
    for path in written:
        print(f"  {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
