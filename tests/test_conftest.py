from pathlib import Path

from tests.conftest import setup_tmpdir


def test_setup_tmpdir_creates_files():
    files = {
        Path("test.txt"): "hello world",
        Path("subdir/nested.py"): "print('test')",
    }
    tmpdir = setup_tmpdir(files)
    input_dir = tmpdir / "input"
    assert input_dir.exists()
    assert (input_dir / "test.txt").read_text() == "hello world"
    assert (input_dir / "subdir/nested.py").read_text() == "print('test')"


def test_setup_tmpdir_empty_files():
    tmpdir = setup_tmpdir({})
    input_dir = tmpdir / "input"
    assert input_dir.exists()
    assert list(input_dir.iterdir()) == []


def test_setup_tmpdir_creates_nested_dirs():
    files = {Path("a/b/c/deep.txt"): "content"}
    tmpdir = setup_tmpdir(files)
    deep_file = tmpdir / "input/a/b/c/deep.txt"
    assert deep_file.exists()
    assert deep_file.read_text() == "content"
