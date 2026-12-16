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


def _top_level_values(path):
    import ast

    values = {}
    for node in ast.parse(path.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name):
                    values[t.id] = ast.unparse(node.value)
    return values


def test_snippet_constants_do_not_clash_with_template():
    """テンプレートの下に貼ったとき、MOD などを別の値で上書きしないこと。"""
    template = _top_level_values(ROOT / "template.py")
    for path in SNIPPETS:
        for name, value in _top_level_values(path).items():
            if name in template:
                assert value == template[name], f"{path}: {name} = {value}"
