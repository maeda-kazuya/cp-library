"""全スニペットが単体で読み込めて、読み込み時に入出力しないことを確認する。"""
import pathlib
import runpy

import pytest

from conftest import ROOT

SNIPPETS = sorted((ROOT / "lib").rglob("*.py"))


@pytest.mark.parametrize("path", SNIPPETS, ids=lambda p: str(p.relative_to(ROOT)))
def test_snippet_runs_standalone(path, capsys, monkeypatch):
    monkeypatch.setattr("sys.stdin", None)  # 読み込み時の input() を検出
    runpy.run_path(str(path), run_name="snippet")
    assert capsys.readouterr().out == ""


def test_snippet_does_not_import_other_snippets():
    for path in SNIPPETS:
        text = path.read_text(encoding="utf-8")
        assert "from lib" not in text and "import lib" not in text, path
