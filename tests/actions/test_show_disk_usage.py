import os
from pro_filer.actions.main_actions import show_disk_usage  # NOQA
from pro_filer.cli_helpers import _get_printable_file_path


def test_printing_correct_message(capsys, tmp_path):
    first_file = tmp_path / "app.py"
    second_file = tmp_path / "__init__.py"
    context = {
        "all_files": [
            str(first_file),
            str(second_file),
        ]
    }
    first_file.write_text('oi')
    second_file.write_text('oi')

    total_size = sum(os.path.getsize(file) for file in context["all_files"])

    expected_message = []
    for file_path in sorted(
        context["all_files"], key=os.path.getsize, reverse=True
    ):
        file_size = os.path.getsize(file_path)
        expected_message.append(
            f"'{_get_printable_file_path(file_path)}':".ljust(70) +
            f" {file_size} ({int(file_size / total_size * 100)}%)"
        )
    expected_message.append(f"Total size: {total_size}\n")

    show_disk_usage(context)
    captured = capsys.readouterr()

    assert '\n'.join(expected_message) == captured.out


def test_error_printing_wrong_sorted_message(capsys, tmp_path):
    first_file = tmp_path / "app.py"
    second_file = tmp_path / "__init__.py"
    context = {
        "all_files": [
            str(first_file),
            str(second_file),
        ]
    }
    first_file.write_text('oi, e ai?')
    second_file.write_text('oi')

    total_size = sum(os.path.getsize(file) for file in context["all_files"])

    expected_message = []
    for file_path in sorted(
        context["all_files"], key=os.path.getsize
    ):
        file_size = os.path.getsize(file_path)
        expected_message.append(
            f"'{_get_printable_file_path(file_path)}':".ljust(70) +
            f" {file_size} ({int(file_size / total_size * 100)}%)"
        )
    expected_message.append(f"Total size: {total_size}\n")

    show_disk_usage(context)
    captured = capsys.readouterr()

    assert '\n'.join(expected_message) != captured.out
