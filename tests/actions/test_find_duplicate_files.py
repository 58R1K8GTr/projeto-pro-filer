from itertools import combinations
import pytest
from pro_filer.actions.main_actions import find_duplicate_files  # NOQA


def test_printing_an_empty_array(tmp_path):
    first_file = tmp_path / 'oi.txt'
    second_file = tmp_path / 'ola.txt'
    first_file.write_text('olá')
    second_file.write_text('oi')
    context = {
        "all_files": [
            str(first_file),
            str(second_file)
        ]
    }

    output = find_duplicate_files(context)

    assert not output


def test_printing_duplicate_files(tmp_path):
    first_file = tmp_path / 'oi.txt'
    second_file = tmp_path / 'ola.txt'
    first_file.write_text('oi')
    second_file.write_text('oi')
    context = {
        "all_files": [
            str(first_file),
            str(second_file)
        ]
    }

    output = find_duplicate_files(context)

    expected = list(
        combinations((str(first_file), str(second_file)), 2)
    )

    assert expected == output


def test_raises_ValueError_when_are_no_files():
    context = {
        "all_files": ['file_not_exists.txt', 'other_file_not_exists.txt']
    }

    with pytest.raises(ValueError):
        find_duplicate_files(context)
