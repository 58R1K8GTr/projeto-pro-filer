from pro_filer.actions.main_actions import show_preview  # NOQA
import pytest


@pytest.mark.dependency
def test_printing_correct_message(capsys, faker):
    context = {
        "all_files": [faker.file_name() for _ in range(3)],
        "all_dirs": [faker.file_path(depth=3, extension='') for _ in range(4)],
    }

    show_preview(context)
    captured = capsys.readouterr()

    expected = (
        'Found 3 files and 4 directories\n'
        f"First 5 files: {context['all_files'][:5]}\n"
        f"First 5 directories: {context['all_dirs'][:5]}\n"
    )

    assert expected == captured.out


@pytest.mark.dependency
def test_printing_files_and_directories_above_5(capsys, faker):
    context = {
        "all_files": [faker.file_name() for _ in range(7)],
        "all_dirs": [faker.file_path(depth=3, extension='') for _ in range(7)],
    }

    show_preview(context)
    captured = capsys.readouterr()

    expected = (
        'Found 7 files and 7 directories\n'
        f"First 5 files: {context['all_files'][:5]}\n"
        f"First 5 directories: {context['all_dirs'][:5]}\n"
    )

    assert expected == captured.out


@pytest.mark.dependency
def test_printing_0_files_and_0_directories(capsys):
    context = {
        "all_files": [],
        "all_dirs": [],
    }

    show_preview(context)
    captured = capsys.readouterr()

    expected = (
        'Found 0 files and 0 directories\n'
    )

    assert expected == captured.out
