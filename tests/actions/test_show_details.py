from unittest.mock import Mock
import os
from datetime import date
from pro_filer.actions.main_actions import show_details  # NOQA


def test_printing_file_does_not_exist(capsys):
    path = 'Trybe_logo.png'
    context = {
        "base_path": path
    }
    show_details(context)
    captured = capsys.readouterr()

    expected = "File 'Trybe_logo.png' does not exist\n"

    assert expected == captured.out


def test_printing_correct_message(capsys, tmp_path):
    path = tmp_path / 'Trybe_logo.png'
    path.write_text('qualquer texto')
    context = {
        "base_path": str(path)
    }

    show_details(context)
    captured = capsys.readouterr()
    formated_data = date.fromtimestamp(os.path.getmtime(path))

    expected = (
        'File name: Trybe_logo.png\n'
        f'File size in bytes: {os.path.getsize(path)}\n'
        'File type: file\n'
        f'File extension: .png\n'
        f'Last modified date: {formated_data}\n'
    )

    assert expected == captured.out


def test_printing_correct_message_with_folder(capsys, tmp_path):
    path = tmp_path / 'folder'
    path.mkdir()
    context = {
        "base_path": str(path)
    }

    show_details(context)
    captured = capsys.readouterr()
    formated_data = date.fromtimestamp(os.path.getmtime(path))

    expected = (
        'File name: folder\n'
        f'File size in bytes: {os.path.getsize(path)}\n'
        'File type: directory\n'
        f'File extension: [no extension]\n'
        f'Last modified date: {formated_data}\n'
    )

    assert expected == captured.out
