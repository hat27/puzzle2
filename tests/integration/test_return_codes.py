import pytest

from puzzle2 import constants
from puzzle2.Puzzle import Puzzle


def test_return_code_values():
    # These values are shared with existing tasks and saved batch results.
    assert constants.RETURNCODE_UNSTARTED == -1
    assert constants.RETURNCODE_SUCCESS == 0
    assert constants.RETURNCODE_ERROR == 1
    assert constants.RETURNCODE_SKIPPED == 2
    assert constants.RETURNCODE_BREAK == 3
    assert constants.RETURNCODE_MODULE_NOT_FOUND == 4
    assert constants.RETURNCODE_MODULE_IMPORT_ERROR == 4
    assert constants.RETURNCODE_MODULE_FUNC_MISSING == 4
    assert constants.RETURNCODE_MODULE_EXECUTION_ERROR == 4
    assert constants.RETURNCODE_REQUIRED_KEY_NOT_FOUND == 5


@pytest.mark.parametrize("code, expected", [
    (constants.RETURNCODE_SUCCESS, [0, 0]),
    (constants.RETURNCODE_SKIPPED, [2, 0]),
    (constants.RETURNCODE_ERROR, [1]),
    (constants.RETURNCODE_BREAK, [3]),
    (42, [42]),
])
def test_break_on_exceptions(code, expected, tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(tmp_path))
    (tmp_path / "return_status.py").write_text(
        'def main(event, context):\n'
        '    return {"return_code": event["data"]["status"]}\n'
    )
    puzzle = Puzzle("return_codes", new=True)
    tasks = [
        {"module": "return_status", "break_on_exceptions": True},
        {"module": "tasks.win.mock"},
    ]
    puzzle.play([{"step": "main", "tasks": tasks}], {"main": {"status": code, "name": "item"}})
    assert puzzle.logger.details.get_return_codes() == expected


def test_module_failures_keep_their_numeric_code(tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(tmp_path))
    (tmp_path / "bad_import.py").write_text("import missing_task_dependency\n")
    (tmp_path / "missing_main.py").write_text("")
    puzzle = Puzzle("module_errors", new=True)
    tasks = [
        {"module": "missing_task_module"},
        {"module": "bad_import"},
        {"module": "missing_main"},
        {"module": "tasks.win.rename_namespace_with_error"},
    ]
    puzzle.play([{"step": "main", "tasks": tasks}], {"main": {"name": "item"}})
    assert puzzle.logger.details.get_return_codes() == [4, 4, 4, 4]
    assert [entry["header"] for entry in puzzle.logger.details.get_header()] == [
        "import error: missing_task_module.py",
        "import error: bad_import.py",
        "execute error: missing_main.py",
        "execute error: rename_namespace_with_error.py",
    ]
