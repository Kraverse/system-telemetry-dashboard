from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_project_metadata_files_exist() -> None:
    """The initial repository scaffold includes its core project files."""
    assert (ROOT / "README.md").is_file()
    assert (ROOT / "requirements.txt").is_file()
    assert (ROOT / ".gitignore").is_file()
