from grades import average


def test_normal_list():
    assert average([80, 90, 100]) == 90


def test_single_grade():
    assert average([75]) == 75


def test_empty_list():
    # Rule for this lab: an empty list returns 0
    assert average([]) == 0


def test_decimal_average():
    assert average([88, 91]) == 89.5
