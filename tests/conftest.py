import tempfile
from pathlib import Path
from typing import Mapping


def setup_tmpdir(files: Mapping[Path, str]) -> Path:
    tmpdir = Path(tempfile.mkdtemp())
    input_dir = tmpdir / "input"
    input_dir.mkdir(parents=True, exist_ok=True)
    for file_path, content in files.items():
        path = input_dir / file_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
    return tmpdir
