# Black-box testing: Random Testing
# Tool: Pynguin (generated with seed 3095), run with pytest

import src.organise_categories as organise_categories_


def test_0():
    var_0 = organise_categories_.organise_categories(category="w|Fy*<Yj\x0ch")
    var_32 = organise_categories_.organise_categories(category=var_0)
    assert var_32 is False


def test_1():
    organise_categories_.organise_categories(category="w|Fy*<Yj\x0ch")


def test_2():
    var_4 = organise_categories_.organise_categories(
        category="^1f<k\r@1I", file_path=bytes
    )
    assert var_4 is False


def test_3():
    var_4 = organise_categories_.organise_categories(category="")
    assert var_4 is False
    organise_categories_.organise_categories(category="bb")


def test_4():
    var_4 = organise_categories_.organise_categories(
        category="[\x0c%~-q@\n=fw3'\n?_n<\r- ", file_path="/S;8|c^bZ8K54dw6\x0c"
    )
    assert var_4 is False


def test_5():
    var_40 = "electronics"
    organise_categories_.organise_categories(category="*Rd~q{Oh_")
    var_47 = organise_categories_.organise_categories(category=var_40)
    var_50 = organise_categories_.organise_categories(category=var_47)
    assert var_50 is False
    organise_categories_.organise_categories(
        category=complex(2651.02, -39.0), file_path=var_50
    )
    var_56 = str
    organise_categories_.organise_categories(category=var_56)