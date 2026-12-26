from pathlib import Path

import pytest

from apps.channels.adapters.mode_catalog import YamlModeCatalog

DOCUMENT = """
- id: pocket-guide@2
  name: Pocket guide
  media_type: document
  workflow: guide@3
  format: Pocket
"""


def test_load_custom_mode(tmp_path: Path) -> None:
    path = tmp_path / "modes.yaml"
    path.write_text(DOCUMENT)
    (mode,) = YamlModeCatalog(path).list_modes()
    assert (mode.id, mode.workflow, mode.video) == ("pocket-guide@2", "guide@3", None)


@pytest.mark.parametrize(
    "source",
    [
        DOCUMENT * 2,
        DOCUMENT.replace("guide@3", "guide"),
        DOCUMENT.replace("document", "video"),
        DOCUMENT + "  video: {min_seconds: 1, max_seconds: 5}",
    ],
)
def test_reject_invalid_catalog(tmp_path: Path, source: str) -> None:
    path = tmp_path / "modes.yaml"
    path.write_text(source)
    with pytest.raises(ValueError):
        YamlModeCatalog(path)
