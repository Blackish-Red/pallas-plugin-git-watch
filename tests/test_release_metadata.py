from __future__ import annotations

import json
import re
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parents[1]


def test_release_versions_are_consistent():
    metadata = (PLUGIN_ROOT / "__init__.py").read_text()
    plugin_version = re.search(r'"version":\s*"([^"]+)"', metadata).group(1)
    index_version = json.loads((PLUGIN_ROOT / "community-index.entry.json").read_text())["version"]
    changelog_version = re.search(r"^## \[([^\]]+)\]", (PLUGIN_ROOT / "CHANGELOG.md").read_text(), re.MULTILINE).group(
        1
    )

    assert plugin_version == index_version == changelog_version
