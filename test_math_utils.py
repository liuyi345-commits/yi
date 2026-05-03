import pytest

from math_utils import safe_average


def test_safe_average_normal_case():
    assert safe_average([1, 2, 3, 4]) == 2.5


def test_safe_average_empty_list_raises_value_error():
    with pytest.raises(ValueError, match="不能为空"):
        safe_average([])
