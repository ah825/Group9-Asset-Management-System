#  This file was automatically generated using Pynguin.

import pytest
import sys
import src.filter_assets

filter_assets_ = sys.modules["src.filter_assets"]


def test_0():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False


def test_1():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False


def test_2():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(category=var_1)
    assert var_2 is False


def test_3():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False


def test_4():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(category=var_1)
    assert var_2 is False
    var_3 = filter_assets_.filter_assets(category=var_1, min_value=())
    assert var_3 is False


def test_5():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = lambda *args, **kwargs: False
    var_3 = filter_assets_.filter_assets(category=False, file_path=var_2)
    assert var_3 is False
    var_4 = filter_assets_.filter_assets(category=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets_menu
    var_6 = filter_assets_.filter_assets(max_value=var_5)
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(min_value=True)
    assert var_7 is False
    var_8 = filter_assets_.filter_assets(
        status=var_3, min_value=var_0, file_path=-683.51
    )
    assert var_8 is False


def test_6():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    filter_assets_.filter_assets()


def test_7():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = lambda *args, **kwargs: False
    var_3 = filter_assets_.filter_assets(category=False, file_path=var_2)
    assert var_3 is False
    var_4 = filter_assets_.filter_assets(category=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets_menu
    var_6 = filter_assets_.filter_assets(max_value=var_5)
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(min_value=True)
    assert var_7 is False
    var_8 = filter_assets_.filter_assets(
        status=var_3, min_value=var_0, file_path=-683.51
    )
    assert var_8 is False
    var_9 = filter_assets_.filter_assets_menu
    var_10 = filter_assets_.filter_assets(max_value=var_9)
    assert var_10 is False
    var_11 = lambda *args, **kwargs: False
    var_12 = filter_assets_.filter_assets(category=False, file_path=var_11)
    assert var_12 is False
    var_13 = filter_assets_.filter_assets_menu
    var_14 = filter_assets_.filter_assets(max_value=var_13)
    assert var_14 is False
    var_15 = filter_assets_.filter_assets(min_value=True)
    assert var_15 is False
    var_16 = lambda *args, **kwargs: False
    var_17 = filter_assets_.filter_assets(category=False, file_path=var_16)
    assert var_17 is False
    var_18 = filter_assets_.filter_assets(category=var_17)
    assert var_18 is False
    var_19 = lambda *args, **kwargs: False
    var_20 = filter_assets_.filter_assets(category=False, file_path=var_19)
    assert var_20 is False
    var_21 = filter_assets_.filter_assets(category=var_20)
    assert var_21 is False
    var_22 = filter_assets_.filter_assets(category=var_20, min_value=())
    assert var_22 is False
    var_23 = filter_assets_.filter_assets_menu
    var_24 = filter_assets_.filter_assets(max_value=var_23)
    assert var_24 is False
    var_25 = filter_assets_.filter_assets(min_value=True)
    assert var_25 is False
    filter_assets_.filter_assets()
    var_27 = filter_assets_.filter_assets(
        location={},
        min_value=complex(2448.8, 330.53),
        file_path={"Choose a ": "}4\x0b6\x0b"},
    )
    assert var_27 is False


def test_8():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    var_3 = lambda *args, **kwargs: False
    var_4 = filter_assets_.filter_assets(category=False, file_path=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets(category=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(category=var_4, min_value=())
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(
        status=var_4, location=var_0, max_value=var_0, file_path=var_3
    )
    assert var_7 is False


def test_9():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = lambda *args, **kwargs: False
    var_3 = filter_assets_.filter_assets(category=False, file_path=var_2)
    assert var_3 is False
    var_4 = lambda *args, **kwargs: False
    var_5 = filter_assets_.filter_assets(category=False, file_path=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(category=var_5)
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(category=var_5, min_value=())
    assert var_7 is False
    var_8 = filter_assets_.filter_assets(max_value=[])
    assert var_8 is False


def test_10():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(category=var_1, status=var_1, file_path=var_0)
    assert var_2 is False


def test_11():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(category=var_1)
    assert var_2 is False
    var_3 = filter_assets_.filter_assets(category=var_1, min_value=())
    assert var_3 is False
    var_4 = filter_assets_.filter_assets_menu
    var_5 = filter_assets_.filter_assets(max_value=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(min_value=True)
    assert var_6 is False
    var_7 = lambda *args, **kwargs: False
    var_8 = filter_assets_.filter_assets(category=False, file_path=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets(category=var_8)
    assert var_9 is False
    var_10 = filter_assets_.filter_assets(category=var_8, min_value=())
    assert var_10 is False
    var_11 = filter_assets_.filter_assets(
        status=var_8, location=var_4, max_value=var_4, file_path=var_7
    )
    assert var_11 is False
    var_12 = filter_assets_.filter_assets_menu
    var_13 = filter_assets_.filter_assets(max_value=var_12)
    assert var_13 is False
    var_14 = filter_assets_.filter_assets(min_value=True)
    assert var_14 is False
    var_15 = filter_assets_.filter_assets()
    var_16 = filter_assets_.filter_assets(location=var_7, min_value=var_15)
    assert var_16 is False


def test_12():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    filter_assets_.filter_assets()
    var_4 = lambda *args, **kwargs: False
    var_5 = filter_assets_.filter_assets(category=False, file_path=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(
        category=var_1, min_value=var_0, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_6 is False


def test_13():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = lambda *args, **kwargs: False
    var_3 = filter_assets_.filter_assets(category=False, file_path=var_2)
    assert var_3 is False
    var_4 = lambda *args, **kwargs: False
    var_5 = filter_assets_.filter_assets(category=False, file_path=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(category=var_5)
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(category=var_5, min_value=())
    assert var_7 is False
    var_8 = filter_assets_.filter_assets(max_value=[])
    assert var_8 is False
    var_9 = lambda *args, **kwargs: False
    var_10 = filter_assets_.filter_assets(category=False, file_path=var_9)
    assert var_10 is False
    var_11 = filter_assets_.filter_assets(category=var_10)
    assert var_11 is False
    var_12 = filter_assets_.filter_assets_menu
    var_13 = filter_assets_.filter_assets(max_value=var_12)
    assert var_13 is False
    var_14 = filter_assets_.filter_assets(min_value=True)
    assert var_14 is False
    filter_assets_.filter_assets()
    var_16 = filter_assets_.filter_assets_menu
    var_17 = filter_assets_.filter_assets(max_value=var_16)
    assert var_17 is False
    var_18 = filter_assets_.filter_assets(min_value=True)
    assert var_18 is False
    filter_assets_.filter_assets()
    var_20 = lambda *args, **kwargs: False
    var_21 = filter_assets_.filter_assets(category=False, file_path=var_20)
    assert var_21 is False
    var_22 = filter_assets_.filter_assets(
        category=var_17, min_value=var_16, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_22 is False
    var_23 = lambda *args, **kwargs: False
    var_24 = filter_assets_.filter_assets(category=False, file_path=var_23)
    assert var_24 is False
    filter_assets_.filter_assets()


def test_14():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(category=var_1, status=var_1, file_path=var_0)
    assert var_2 is False
    var_3 = filter_assets_.filter_assets_menu
    var_4 = filter_assets_.filter_assets(max_value=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets(min_value=True)
    assert var_5 is False
    var_6 = lambda *args, **kwargs: False
    var_7 = filter_assets_.filter_assets(category=False, file_path=var_6)
    assert var_7 is False
    var_8 = filter_assets_.filter_assets(category=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets(category=var_7, min_value=())
    assert var_9 is False
    var_10 = filter_assets_.filter_assets(
        status=var_7, location=var_3, max_value=var_3, file_path=var_6
    )
    assert var_10 is False
    var_11 = filter_assets_.filter_assets_menu
    var_12 = filter_assets_.filter_assets(max_value=var_11)
    assert var_12 is False
    var_13 = filter_assets_.filter_assets(min_value=True)
    assert var_13 is False
    var_14 = lambda *args, **kwargs: False
    var_15 = filter_assets_.filter_assets(category=False, file_path=var_14)
    assert var_15 is False
    var_16 = filter_assets_.filter_assets(category=var_15)
    assert var_16 is False
    var_17 = filter_assets_.filter_assets(category=var_15, min_value=())
    assert var_17 is False
    var_18 = lambda *args, **kwargs: False
    var_19 = filter_assets_.filter_assets(category=False, file_path=var_18)
    assert var_19 is False
    var_20 = lambda *args, **kwargs: False
    var_21 = filter_assets_.filter_assets(category=False, file_path=var_20)
    assert var_21 is False
    var_22 = filter_assets_.filter_assets(category=var_21)
    assert var_22 is False
    var_23 = filter_assets_.filter_assets_menu
    var_24 = filter_assets_.filter_assets(max_value=var_23)
    assert var_24 is False
    var_25 = filter_assets_.filter_assets(min_value=True)
    assert var_25 is False
    var_26 = filter_assets_.filter_assets(
        status=var_21, min_value=var_18, file_path=-683.51
    )
    assert var_26 is False
    var_27 = lambda *args, **kwargs: False
    var_28 = filter_assets_.filter_assets(category=False, file_path=var_27)
    assert var_28 is False
    var_29 = filter_assets_.filter_assets_menu
    var_30 = filter_assets_.filter_assets(max_value=var_29)
    assert var_30 is False
    var_31 = filter_assets_.filter_assets(min_value=True)
    assert var_31 is False
    filter_assets_.filter_assets()
    var_33 = filter_assets_.filter_assets_menu
    var_34 = filter_assets_.filter_assets(max_value=var_33)
    assert var_34 is False
    var_35 = filter_assets_.filter_assets(status=var_0, location=None, min_value=var_21)
    assert var_35 is False


def test_15():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    var_3 = filter_assets_.filter_assets_menu
    var_4 = filter_assets_.filter_assets(max_value=var_3)
    assert var_4 is False
    var_5 = lambda *args, **kwargs: False
    var_6 = filter_assets_.filter_assets(category=False, file_path=var_5)
    assert var_6 is False
    var_7 = lambda *args, **kwargs: False
    var_8 = filter_assets_.filter_assets(category=False, file_path=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets(category=var_8)
    assert var_9 is False
    var_10 = filter_assets_.filter_assets(category=var_8, min_value=())
    assert var_10 is False
    var_11 = lambda *args, **kwargs: False
    var_12 = filter_assets_.filter_assets(category=False, file_path=var_11)
    assert var_12 is False
    var_13 = lambda *args, **kwargs: False
    var_14 = filter_assets_.filter_assets(category=False, file_path=var_13)
    assert var_14 is False
    var_15 = filter_assets_.filter_assets(category=var_14)
    assert var_15 is False
    var_16 = filter_assets_.filter_assets_menu
    var_17 = filter_assets_.filter_assets(max_value=var_16)
    assert var_17 is False
    var_18 = filter_assets_.filter_assets(min_value=True)
    assert var_18 is False
    var_19 = filter_assets_.filter_assets(
        status=var_14, min_value=var_11, file_path=-683.51
    )
    assert var_19 is False
    var_20 = filter_assets_.filter_assets(
        location=var_9, min_value=var_10, max_value=var_11
    )
    assert var_20 is False


def test_16():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets_menu
    var_3 = filter_assets_.filter_assets(max_value=var_2)
    assert var_3 is False
    var_4 = filter_assets_.filter_assets(min_value=True)
    assert var_4 is False
    filter_assets_.filter_assets()
    var_6 = filter_assets_.filter_assets_menu
    var_7 = filter_assets_.filter_assets(max_value=var_6)
    assert var_7 is False
    var_8 = filter_assets_.filter_assets(min_value=True)
    assert var_8 is False
    filter_assets_.filter_assets()


def test_17():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    filter_assets_.filter_assets()
    var_4 = lambda *args, **kwargs: False
    var_5 = filter_assets_.filter_assets(category=False, file_path=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(category=var_5)
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(category=var_5, min_value=())
    assert var_7 is False
    var_8 = filter_assets_.filter_assets_menu
    var_9 = filter_assets_.filter_assets(max_value=var_8)
    assert var_9 is False
    var_10 = filter_assets_.filter_assets(category=var_9, status=var_9, file_path=var_8)
    assert var_10 is False
    var_11 = filter_assets_.filter_assets_menu
    var_12 = filter_assets_.filter_assets(max_value=var_11)
    assert var_12 is False
    var_13 = filter_assets_.filter_assets_menu
    var_14 = filter_assets_.filter_assets(max_value=var_13)
    assert var_14 is False
    var_15 = filter_assets_.filter_assets(min_value=True)
    assert var_15 is False
    filter_assets_.filter_assets()
    var_17 = lambda *args, **kwargs: False
    var_18 = filter_assets_.filter_assets(category=False, file_path=var_17)
    assert var_18 is False
    var_19 = filter_assets_.filter_assets(
        category=var_14, min_value=var_13, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_19 is False
    var_20 = filter_assets_.filter_assets_menu
    var_21 = filter_assets_.filter_assets(max_value=var_20)
    assert var_21 is False
    var_22 = lambda *args, **kwargs: False
    var_23 = filter_assets_.filter_assets(category=False, file_path=var_22)
    assert var_23 is False
    var_24 = lambda *args, **kwargs: False
    var_25 = filter_assets_.filter_assets(category=False, file_path=var_24)
    assert var_25 is False
    var_26 = filter_assets_.filter_assets(category=var_25)
    assert var_26 is False
    var_27 = filter_assets_.filter_assets(category=var_25, min_value=())
    assert var_27 is False
    var_28 = filter_assets_.filter_assets(max_value=[])
    assert var_28 is False
    var_29 = filter_assets_.filter_assets_menu
    var_30 = filter_assets_.filter_assets(max_value=var_29)
    assert var_30 is False
    var_31 = filter_assets_.filter_assets(min_value=True)
    assert var_31 is False
    var_32 = lambda *args, **kwargs: False
    var_33 = filter_assets_.filter_assets(category=False, file_path=var_32)
    assert var_33 is False
    var_34 = filter_assets_.filter_assets(category=var_33)
    assert var_34 is False
    var_35 = filter_assets_.filter_assets(category=var_33, min_value=())
    assert var_35 is False
    var_36 = filter_assets_.filter_assets(
        status=var_33, location=var_29, max_value=var_29, file_path=var_32
    )
    assert var_36 is False
    filter_assets_.filter_assets()


def test_18():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    filter_assets_.filter_assets()
    var_4 = lambda *args, **kwargs: False
    var_5 = filter_assets_.filter_assets(category=False, file_path=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(
        category=var_1, min_value=var_0, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_6 is False
    var_7 = filter_assets_.filter_assets_menu
    var_8 = filter_assets_.filter_assets(max_value=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets(min_value=True)
    assert var_9 is False
    var_10 = lambda *args, **kwargs: False
    var_11 = filter_assets_.filter_assets(category=False, file_path=var_10)
    assert var_11 is False
    var_12 = filter_assets_.filter_assets(category=var_11)
    assert var_12 is False
    var_13 = filter_assets_.filter_assets(category=var_11, min_value=())
    assert var_13 is False
    var_14 = filter_assets_.filter_assets(
        status=var_11, location=var_7, max_value=var_7, file_path=var_10
    )
    assert var_14 is False
    var_15 = lambda *args, **kwargs: False
    var_16 = filter_assets_.filter_assets(category=False, file_path=var_15)
    assert var_16 is False
    var_17 = lambda *args, **kwargs: False
    var_18 = filter_assets_.filter_assets(category=False, file_path=var_17)
    assert var_18 is False
    var_19 = filter_assets_.filter_assets(category=var_18)
    assert var_19 is False
    var_20 = filter_assets_.filter_assets_menu
    var_21 = filter_assets_.filter_assets(max_value=var_20)
    assert var_21 is False
    var_22 = filter_assets_.filter_assets(min_value=True)
    assert var_22 is False
    var_23 = filter_assets_.filter_assets(
        status=var_18, min_value=var_15, file_path=-683.51
    )
    assert var_23 is False
    var_24 = filter_assets_.filter_assets_menu
    var_25 = filter_assets_.filter_assets(max_value=var_24)
    assert var_25 is False
    var_26 = filter_assets_.filter_assets(min_value=True)
    assert var_26 is False
    filter_assets_.filter_assets()
    var_28 = filter_assets_.filter_assets_menu
    var_29 = filter_assets_.filter_assets(max_value=var_28)
    assert var_29 is False
    var_30 = filter_assets_.filter_assets_menu
    var_31 = filter_assets_.filter_assets(max_value=var_30)
    assert var_31 is False
    var_32 = filter_assets_.filter_assets(
        category=var_31, status=var_31, file_path=var_30
    )
    assert var_32 is False
    var_33 = filter_assets_.filter_assets_menu
    var_34 = filter_assets_.filter_assets(max_value=var_33)
    assert var_34 is False
    var_35 = filter_assets_.filter_assets(min_value=True)
    assert var_35 is False
    var_36 = lambda *args, **kwargs: False
    var_37 = filter_assets_.filter_assets(category=False, file_path=var_36)
    assert var_37 is False
    var_38 = filter_assets_.filter_assets(category=var_37)
    assert var_38 is False
    var_39 = filter_assets_.filter_assets(location=var_5, file_path=False)
    assert var_39 is False


def test_19():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = lambda *args, **kwargs: False
    var_3 = filter_assets_.filter_assets(category=False, file_path=var_2)
    assert var_3 is False
    var_4 = filter_assets_.filter_assets(category=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets_menu
    var_6 = filter_assets_.filter_assets(max_value=var_5)
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(min_value=True)
    assert var_7 is False
    var_8 = filter_assets_.filter_assets(
        status=var_3, min_value=var_0, file_path=-683.51
    )
    assert var_8 is False
    var_9 = lambda *args, **kwargs: False
    var_10 = filter_assets_.filter_assets(category=False, file_path=var_9)
    assert var_10 is False
    var_11 = filter_assets_.filter_assets(category=var_10)
    assert var_11 is False
    var_12 = filter_assets_.filter_assets_menu
    var_13 = filter_assets_.filter_assets(max_value=var_12)
    assert var_13 is False
    var_14 = filter_assets_.filter_assets(min_value=True)
    assert var_14 is False
    filter_assets_.filter_assets()
    var_16 = lambda *args, **kwargs: False
    var_17 = filter_assets_.filter_assets(category=False, file_path=var_16)
    assert var_17 is False
    var_18 = filter_assets_.filter_assets(category=var_17)
    assert var_18 is False
    var_19 = filter_assets_.filter_assets(category=var_17, min_value=())
    assert var_19 is False
    var_20 = filter_assets_.filter_assets_menu
    var_21 = filter_assets_.filter_assets(max_value=var_20)
    assert var_21 is False
    var_22 = filter_assets_.filter_assets(min_value=True)
    assert var_22 is False
    filter_assets_.filter_assets()
    var_24 = lambda *args, **kwargs: False
    var_25 = filter_assets_.filter_assets(category=False, file_path=var_24)
    assert var_25 is False
    var_26 = filter_assets_.filter_assets(
        category=var_21, min_value=var_20, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_26 is False
    var_27 = lambda *args, **kwargs: False
    var_28 = filter_assets_.filter_assets(category=False, file_path=var_27)
    assert var_28 is False
    var_29 = filter_assets_.filter_assets_menu
    var_30 = filter_assets_.filter_assets(max_value=var_29)
    assert var_30 is False
    var_31 = filter_assets_.filter_assets(min_value=True)
    assert var_31 is False
    var_32 = filter_assets_.filter_assets_menu
    var_33 = filter_assets_.filter_assets(max_value=var_32)
    assert var_33 is False
    var_34 = lambda *args, **kwargs: False
    var_35 = filter_assets_.filter_assets(category=False, file_path=var_34)
    assert var_35 is False
    var_36 = lambda *args, **kwargs: False
    var_37 = filter_assets_.filter_assets(category=False, file_path=var_36)
    assert var_37 is False
    var_38 = filter_assets_.filter_assets(category=var_37)
    assert var_38 is False
    var_39 = filter_assets_.filter_assets(category=var_37, min_value=())
    assert var_39 is False
    var_40 = filter_assets_.filter_assets(max_value=[])
    assert var_40 is False
    var_41 = filter_assets_.filter_assets(
        min_value=var_29,
        max_value=b"\xebk\xb0~\xf4L\xf2\xcf\x1c\xb2v\xecF\xf3\x99\x95\xa3\xa8",
        file_path=1720,
    )
    assert var_41 is False


def test_20():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    filter_assets_.filter_assets()
    var_4 = lambda *args, **kwargs: False
    var_5 = filter_assets_.filter_assets(category=False, file_path=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(category=var_5)
    assert var_6 is False
    var_7 = lambda *args, **kwargs: False
    var_8 = filter_assets_.filter_assets(category=False, file_path=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets(file_path=complex(-1262.8166022, 1173.27056))
    assert var_9 is False


@pytest.mark.xfail(strict=True)
def test_21():
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_22():
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_23():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_24():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = lambda *args, **kwargs: False
    var_3 = filter_assets_.filter_assets(category=False, file_path=var_2)
    assert var_3 is False
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_25():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    var_3 = lambda *args, **kwargs: False
    var_4 = filter_assets_.filter_assets(category=False, file_path=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets(category=var_4)
    assert var_5 is False
    filter_assets_.filter_assets_menu(file_path=var_1)


@pytest.mark.xfail(strict=True)
def test_26():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(category=var_1)
    assert var_2 is False
    var_3 = filter_assets_.filter_assets(category=var_1, min_value=())
    assert var_3 is False
    filter_assets_.filter_assets_menu(file_path=var_1)


def test_27():
    var_0 = bool
    var_1 = filter_assets_.filter_assets(
        category=(), location=[], min_value=(), file_path=var_0
    )
    assert var_1 is False


def test_28():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets_menu
    var_3 = filter_assets_.filter_assets(max_value=var_2)
    assert var_3 is False
    var_4 = filter_assets_.filter_assets(min_value=True)
    assert var_4 is False
    var_5 = lambda *args, **kwargs: False
    var_6 = filter_assets_.filter_assets(category=False, file_path=var_5)
    assert var_6 is False
    var_7 = lambda *args, **kwargs: False
    var_8 = filter_assets_.filter_assets(category=False, file_path=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets(category=var_8)
    assert var_9 is False
    var_10 = filter_assets_.filter_assets_menu
    var_11 = filter_assets_.filter_assets(max_value=var_10)
    assert var_11 is False
    var_12 = filter_assets_.filter_assets(min_value=True)
    assert var_12 is False
    var_13 = filter_assets_.filter_assets(
        status=var_8, min_value=var_5, file_path=-683.51
    )
    assert var_13 is False
    var_14 = lambda *args, **kwargs: False
    var_15 = filter_assets_.filter_assets(category=False, file_path=var_14)
    assert var_15 is False
    var_16 = lambda *args, **kwargs: False
    var_17 = filter_assets_.filter_assets(category=False, file_path=var_16)
    assert var_17 is False
    var_18 = filter_assets_.filter_assets(category=var_17)
    assert var_18 is False
    var_19 = lambda *args, **kwargs: False
    var_20 = filter_assets_.filter_assets(category=False, file_path=var_19)
    assert var_20 is False
    var_21 = filter_assets_.filter_assets(category=var_20)
    assert var_21 is False
    var_22 = filter_assets_.filter_assets(category=var_20, min_value=())
    assert var_22 is False
    filter_assets_.filter_assets()


@pytest.mark.xfail(strict=True)
def test_29():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(category=var_1)
    assert var_2 is False
    var_3 = filter_assets_.filter_assets(category=var_1, min_value=())
    assert var_3 is False
    var_4 = lambda *args, **kwargs: False
    var_5 = filter_assets_.filter_assets(category=False, file_path=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(category=var_5)
    assert var_6 is False
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_30():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = lambda *args, **kwargs: False
    var_3 = filter_assets_.filter_assets(category=False, file_path=var_2)
    assert var_3 is False
    var_4 = filter_assets_.filter_assets(category=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets(category=var_3, min_value=())
    assert var_5 is False
    var_6 = lambda *args, **kwargs: False
    var_7 = filter_assets_.filter_assets(category=False, file_path=var_6)
    assert var_7 is False
    var_8 = filter_assets_.filter_assets(category=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets_menu
    var_10 = filter_assets_.filter_assets(max_value=var_9)
    assert var_10 is False
    var_11 = filter_assets_.filter_assets_menu
    var_12 = filter_assets_.filter_assets(max_value=var_11)
    assert var_12 is False
    var_13 = filter_assets_.filter_assets(min_value=True)
    assert var_13 is False
    filter_assets_.filter_assets_menu()


def test_31():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(category=var_1)
    assert var_2 is False
    var_3 = filter_assets_.filter_assets(category=var_1, min_value=())
    assert var_3 is False
    var_4 = filter_assets_.filter_assets_menu
    var_5 = filter_assets_.filter_assets(max_value=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(min_value=True)
    assert var_6 is False
    var_7 = filter_assets_.filter_assets_menu
    var_8 = filter_assets_.filter_assets(max_value=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets(min_value=True)
    assert var_9 is False
    filter_assets_.filter_assets()
    var_11 = filter_assets_.filter_assets_menu
    var_12 = filter_assets_.filter_assets(max_value=var_11)
    assert var_12 is False
    var_13 = filter_assets_.filter_assets(min_value=True)
    assert var_13 is False
    var_14 = lambda *args, **kwargs: False
    var_15 = filter_assets_.filter_assets(category=False, file_path=var_14)
    assert var_15 is False
    var_16 = filter_assets_.filter_assets(category=var_15)
    assert var_16 is False
    var_17 = filter_assets_.filter_assets(category=var_15, min_value=())
    assert var_17 is False
    var_18 = filter_assets_.filter_assets(
        status=var_15, location=var_11, max_value=var_11, file_path=var_14
    )
    assert var_18 is False
    var_19 = lambda *args, **kwargs: False
    var_20 = filter_assets_.filter_assets(category=False, file_path=var_19)
    assert var_20 is False
    var_21 = filter_assets_.filter_assets(category=var_20)
    assert var_21 is False
    var_22 = filter_assets_.filter_assets(
        location={-1767, "<5gz-^P8en.;BYvcCm%"},
        min_value=(-817, "s\\\rC:T7}[1Zh\x0bi", 0),
        max_value=[],
    )
    assert var_22 is False


@pytest.mark.xfail(strict=True)
def test_32():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(category=var_1)
    assert var_2 is False
    var_3 = filter_assets_.filter_assets_menu
    var_4 = filter_assets_.filter_assets(max_value=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets_menu
    var_6 = filter_assets_.filter_assets(max_value=var_5)
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(min_value=True)
    assert var_7 is False
    filter_assets_.filter_assets()
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_33():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(category=var_1)
    assert var_2 is False
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_34():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    var_3 = filter_assets_.filter_assets_menu
    var_4 = filter_assets_.filter_assets(max_value=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets(min_value=True)
    assert var_5 is False
    var_6 = lambda *args, **kwargs: False
    var_7 = filter_assets_.filter_assets(category=False, file_path=var_6)
    assert var_7 is False
    var_8 = filter_assets_.filter_assets(category=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets(category=var_7, min_value=())
    assert var_9 is False
    var_10 = filter_assets_.filter_assets(
        status=var_7, location=var_3, max_value=var_3, file_path=var_6
    )
    assert var_10 is False
    var_11 = filter_assets_.filter_assets_menu
    var_12 = filter_assets_.filter_assets(max_value=var_11)
    assert var_12 is False
    var_13 = lambda *args, **kwargs: False
    var_14 = filter_assets_.filter_assets(category=False, file_path=var_13)
    assert var_14 is False
    var_15 = lambda *args, **kwargs: False
    var_16 = filter_assets_.filter_assets(category=False, file_path=var_15)
    assert var_16 is False
    var_17 = filter_assets_.filter_assets(category=var_16)
    assert var_17 is False
    var_18 = filter_assets_.filter_assets(category=var_16, min_value=())
    assert var_18 is False
    var_19 = filter_assets_.filter_assets(max_value=[])
    assert var_19 is False
    var_20 = lambda *args, **kwargs: False
    var_21 = filter_assets_.filter_assets(category=False, file_path=var_20)
    assert var_21 is False
    var_22 = filter_assets_.filter_assets_menu
    var_23 = filter_assets_.filter_assets(max_value=var_22)
    assert var_23 is False
    var_24 = lambda *args, **kwargs: False
    var_25 = filter_assets_.filter_assets(category=False, file_path=var_24)
    assert var_25 is False
    var_26 = lambda *args, **kwargs: False
    var_27 = filter_assets_.filter_assets(category=False, file_path=var_26)
    assert var_27 is False
    var_28 = filter_assets_.filter_assets(category=var_27)
    assert var_28 is False
    var_29 = filter_assets_.filter_assets_menu
    var_30 = filter_assets_.filter_assets(max_value=var_29)
    assert var_30 is False
    var_31 = filter_assets_.filter_assets(min_value=True)
    assert var_31 is False
    var_32 = filter_assets_.filter_assets(
        status=var_27, min_value=var_24, file_path=-683.51
    )
    assert var_32 is False
    var_33 = filter_assets_.filter_assets_menu
    var_34 = filter_assets_.filter_assets(max_value=var_33)
    assert var_34 is False
    var_35 = filter_assets_.filter_assets(min_value=True)
    assert var_35 is False
    filter_assets_.filter_assets()
    var_37 = lambda *args, **kwargs: False
    var_38 = filter_assets_.filter_assets(category=False, file_path=var_37)
    assert var_38 is False
    var_39 = filter_assets_.filter_assets(category=var_38)
    assert var_39 is False
    var_40 = lambda *args, **kwargs: False
    var_41 = filter_assets_.filter_assets(category=False, file_path=var_40)
    assert var_41 is False
    var_42 = filter_assets_.filter_assets(category=var_41)
    assert var_42 is False
    var_43 = filter_assets_.filter_assets(category=var_41, min_value=())
    assert var_43 is False
    filter_assets_.filter_assets_menu(file_path="nb# 3e'=i+,M\nw6u,f")


@pytest.mark.xfail(strict=True)
def test_35():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = lambda *args, **kwargs: False
    var_3 = filter_assets_.filter_assets(category=False, file_path=var_2)
    assert var_3 is False
    var_4 = lambda *args, **kwargs: False
    var_5 = filter_assets_.filter_assets(category=False, file_path=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(category=var_5)
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(category=var_5, min_value=())
    assert var_7 is False
    var_8 = filter_assets_.filter_assets(max_value=[])
    assert var_8 is False
    var_9 = filter_assets_.filter_assets_menu
    var_10 = filter_assets_.filter_assets(max_value=var_9)
    assert var_10 is False
    var_11 = filter_assets_.filter_assets(min_value=True)
    assert var_11 is False
    filter_assets_.filter_assets()
    var_13 = filter_assets_.filter_assets_menu
    var_14 = filter_assets_.filter_assets(max_value=var_13)
    assert var_14 is False
    var_15 = lambda *args, **kwargs: False
    var_16 = filter_assets_.filter_assets(category=False, file_path=var_15)
    assert var_16 is False
    var_17 = lambda *args, **kwargs: False
    var_18 = filter_assets_.filter_assets(category=False, file_path=var_17)
    assert var_18 is False
    var_19 = filter_assets_.filter_assets(category=var_18)
    assert var_19 is False
    var_20 = filter_assets_.filter_assets_menu
    var_21 = filter_assets_.filter_assets(max_value=var_20)
    assert var_21 is False
    var_22 = filter_assets_.filter_assets(min_value=True)
    assert var_22 is False
    var_23 = filter_assets_.filter_assets(
        status=var_18, min_value=var_15, file_path=-683.51
    )
    assert var_23 is False
    var_24 = filter_assets_.filter_assets_menu
    var_25 = filter_assets_.filter_assets(max_value=var_24)
    assert var_25 is False
    var_26 = filter_assets_.filter_assets(min_value=True)
    assert var_26 is False
    var_27 = lambda *args, **kwargs: False
    var_28 = filter_assets_.filter_assets(category=False, file_path=var_27)
    assert var_28 is False
    var_29 = filter_assets_.filter_assets(category=var_28)
    assert var_29 is False
    var_30 = filter_assets_.filter_assets(category=var_28, min_value=())
    assert var_30 is False
    filter_assets_.filter_assets_menu(
        file_path=b"t(\x9e\xf0\xbb\xbai\x13\xc9m\x94\xf1\xc7\xee"
    )


@pytest.mark.xfail(strict=True)
def test_36():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    var_3 = lambda *args, **kwargs: False
    var_4 = filter_assets_.filter_assets(category=False, file_path=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets(category=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(category=var_4, min_value=())
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(
        status=var_4, location=var_0, max_value=var_0, file_path=var_3
    )
    assert var_7 is False
    var_8 = filter_assets_.filter_assets_menu
    var_9 = filter_assets_.filter_assets(max_value=var_8)
    assert var_9 is False
    var_10 = filter_assets_.filter_assets_menu
    var_11 = filter_assets_.filter_assets(max_value=var_10)
    assert var_11 is False
    var_12 = lambda *args, **kwargs: False
    var_13 = filter_assets_.filter_assets(category=False, file_path=var_12)
    assert var_13 is False
    var_14 = lambda *args, **kwargs: False
    var_15 = filter_assets_.filter_assets(category=False, file_path=var_14)
    assert var_15 is False
    var_16 = filter_assets_.filter_assets(category=var_15)
    assert var_16 is False
    var_17 = filter_assets_.filter_assets(category=var_15, min_value=())
    assert var_17 is False
    var_18 = filter_assets_.filter_assets(max_value=[])
    assert var_18 is False
    var_19 = filter_assets_.filter_assets_menu
    var_20 = filter_assets_.filter_assets(max_value=var_19)
    assert var_20 is False
    var_21 = filter_assets_.filter_assets(min_value=True)
    assert var_21 is False
    filter_assets_.filter_assets()
    var_23 = lambda *args, **kwargs: False
    var_24 = filter_assets_.filter_assets(category=False, file_path=var_23)
    assert var_24 is False
    var_25 = filter_assets_.filter_assets(category=var_24)
    assert var_25 is False
    var_26 = filter_assets_.filter_assets(category=var_24, min_value=())
    assert var_26 is False
    var_27 = lambda *args, **kwargs: False
    var_28 = filter_assets_.filter_assets(category=False, file_path=var_27)
    assert var_28 is False
    var_29 = lambda *args, **kwargs: False
    var_30 = filter_assets_.filter_assets(category=False, file_path=var_29)
    assert var_30 is False
    var_31 = filter_assets_.filter_assets(category=var_30)
    assert var_31 is False
    var_32 = filter_assets_.filter_assets_menu
    var_33 = filter_assets_.filter_assets(max_value=var_32)
    assert var_33 is False
    var_34 = filter_assets_.filter_assets(min_value=True)
    assert var_34 is False
    var_35 = filter_assets_.filter_assets(
        status=var_30, min_value=var_27, file_path=-683.51
    )
    assert var_35 is False
    var_36 = filter_assets_.filter_assets_menu
    var_37 = filter_assets_.filter_assets(max_value=var_36)
    assert var_37 is False
    var_38 = filter_assets_.filter_assets(
        category=var_37, status=var_37, file_path=var_36
    )
    assert var_38 is False
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_37():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    var_3 = lambda *args, **kwargs: False
    var_4 = filter_assets_.filter_assets(category=False, file_path=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets(category=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(category=var_4, min_value=())
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(
        status=var_4, location=var_0, max_value=var_0, file_path=var_3
    )
    assert var_7 is False
    var_8 = lambda *args, **kwargs: False
    var_9 = filter_assets_.filter_assets(category=False, file_path=var_8)
    assert var_9 is False
    var_10 = filter_assets_.filter_assets(category=var_9)
    assert var_10 is False
    var_11 = filter_assets_.filter_assets(category=var_9, min_value=())
    assert var_11 is False
    var_12 = filter_assets_.filter_assets_menu
    var_13 = filter_assets_.filter_assets(max_value=var_12)
    assert var_13 is False
    var_14 = lambda *args, **kwargs: False
    var_15 = filter_assets_.filter_assets(category=False, file_path=var_14)
    assert var_15 is False
    var_16 = filter_assets_.filter_assets(category=var_15)
    assert var_16 is False
    var_17 = filter_assets_.filter_assets_menu
    var_18 = filter_assets_.filter_assets(max_value=var_17)
    assert var_18 is False
    var_19 = lambda *args, **kwargs: False
    var_20 = filter_assets_.filter_assets(category=False, file_path=var_19)
    assert var_20 is False
    var_21 = lambda *args, **kwargs: False
    var_22 = filter_assets_.filter_assets(category=False, file_path=var_21)
    assert var_22 is False
    var_23 = filter_assets_.filter_assets(category=var_22)
    assert var_23 is False
    var_24 = filter_assets_.filter_assets(category=var_22, min_value=())
    assert var_24 is False
    var_25 = filter_assets_.filter_assets(max_value=[])
    assert var_25 is False
    var_26 = filter_assets_.filter_assets_menu
    var_27 = filter_assets_.filter_assets(max_value=var_26)
    assert var_27 is False
    var_28 = filter_assets_.filter_assets(min_value=True)
    assert var_28 is False
    filter_assets_.filter_assets()
    var_30 = filter_assets_.filter_assets_menu
    var_31 = filter_assets_.filter_assets(max_value=var_30)
    assert var_31 is False
    var_32 = filter_assets_.filter_assets(
        category=var_31, status=var_31, file_path=var_30
    )
    assert var_32 is False
    var_33 = filter_assets_.filter_assets_menu
    var_34 = filter_assets_.filter_assets(max_value=var_33)
    assert var_34 is False
    var_35 = filter_assets_.filter_assets(min_value=True)
    assert var_35 is False
    var_36 = lambda *args, **kwargs: False
    var_37 = filter_assets_.filter_assets(category=False, file_path=var_36)
    assert var_37 is False
    var_38 = lambda *args, **kwargs: False
    var_39 = filter_assets_.filter_assets(category=False, file_path=var_38)
    assert var_39 is False
    var_40 = lambda *args, **kwargs: False
    var_41 = filter_assets_.filter_assets(category=False, file_path=var_40)
    assert var_41 is False
    var_42 = filter_assets_.filter_assets(category=var_41)
    assert var_42 is False
    var_43 = filter_assets_.filter_assets_menu
    var_44 = filter_assets_.filter_assets(max_value=var_43)
    assert var_44 is False
    var_45 = filter_assets_.filter_assets(min_value=True)
    assert var_45 is False
    var_46 = filter_assets_.filter_assets(
        status=var_41, min_value=var_38, file_path=-683.51
    )
    assert var_46 is False
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_38():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = lambda *args, **kwargs: False
    var_3 = filter_assets_.filter_assets(category=False, file_path=var_2)
    assert var_3 is False
    var_4 = filter_assets_.filter_assets(category=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets_menu
    var_6 = filter_assets_.filter_assets(max_value=var_5)
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(min_value=True)
    assert var_7 is False
    var_8 = filter_assets_.filter_assets(
        status=var_3, min_value=var_0, file_path=-683.51
    )
    assert var_8 is False
    var_9 = filter_assets_.filter_assets_menu
    var_10 = filter_assets_.filter_assets(max_value=var_9)
    assert var_10 is False
    var_11 = filter_assets_.filter_assets(min_value=True)
    assert var_11 is False
    var_12 = lambda *args, **kwargs: False
    var_13 = filter_assets_.filter_assets(category=False, file_path=var_12)
    assert var_13 is False
    var_14 = filter_assets_.filter_assets(category=var_13)
    assert var_14 is False
    var_15 = filter_assets_.filter_assets(category=var_13, min_value=())
    assert var_15 is False
    var_16 = filter_assets_.filter_assets(
        status=var_13, location=var_9, max_value=var_9, file_path=var_12
    )
    assert var_16 is False
    var_17 = filter_assets_.filter_assets_menu
    var_18 = filter_assets_.filter_assets(max_value=var_17)
    assert var_18 is False
    var_19 = lambda *args, **kwargs: False
    var_20 = filter_assets_.filter_assets(category=False, file_path=var_19)
    assert var_20 is False
    var_21 = lambda *args, **kwargs: False
    var_22 = filter_assets_.filter_assets(category=False, file_path=var_21)
    assert var_22 is False
    var_23 = filter_assets_.filter_assets(category=var_22)
    assert var_23 is False
    var_24 = filter_assets_.filter_assets(category=var_22, min_value=())
    assert var_24 is False
    var_25 = filter_assets_.filter_assets(max_value=[])
    assert var_25 is False
    var_26 = filter_assets_.filter_assets_menu
    var_27 = filter_assets_.filter_assets(max_value=var_26)
    assert var_27 is False
    var_28 = filter_assets_.filter_assets(min_value=True)
    assert var_28 is False
    filter_assets_.filter_assets()
    var_30 = lambda *args, **kwargs: False
    var_31 = filter_assets_.filter_assets(category=False, file_path=var_30)
    assert var_31 is False
    var_32 = filter_assets_.filter_assets(
        category=var_27, min_value=var_26, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_32 is False
    var_33 = lambda *args, **kwargs: False
    var_34 = filter_assets_.filter_assets(category=False, file_path=var_33)
    assert var_34 is False
    var_35 = filter_assets_.filter_assets(category=var_34)
    assert var_35 is False
    var_36 = lambda *args, **kwargs: False
    var_37 = filter_assets_.filter_assets(category=False, file_path=var_36)
    assert var_37 is False
    var_38 = filter_assets_.filter_assets_menu
    var_39 = filter_assets_.filter_assets(max_value=var_38)
    assert var_39 is False
    var_40 = filter_assets_.filter_assets_menu
    var_41 = filter_assets_.filter_assets(max_value=var_40)
    assert var_41 is False
    var_42 = filter_assets_.filter_assets(
        category=var_41, status=var_41, file_path=var_40
    )
    assert var_42 is False
    var_43 = lambda *args, **kwargs: False
    var_44 = filter_assets_.filter_assets(category=False, file_path=var_43)
    assert var_44 is False
    var_45 = filter_assets_.filter_assets(category=var_44)
    assert var_45 is False
    var_46 = filter_assets_.filter_assets(category=var_44, min_value=())
    assert var_46 is False
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_39():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = lambda *args, **kwargs: False
    var_3 = filter_assets_.filter_assets(category=False, file_path=var_2)
    assert var_3 is False
    var_4 = filter_assets_.filter_assets(category=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets_menu
    var_6 = filter_assets_.filter_assets(max_value=var_5)
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(min_value=True)
    assert var_7 is False
    var_8 = filter_assets_.filter_assets(
        status=var_3, min_value=var_0, file_path=-683.51
    )
    assert var_8 is False
    var_9 = filter_assets_.filter_assets_menu
    var_10 = filter_assets_.filter_assets(max_value=var_9)
    assert var_10 is False
    var_11 = filter_assets_.filter_assets(min_value=True)
    assert var_11 is False
    filter_assets_.filter_assets()
    var_13 = lambda *args, **kwargs: False
    var_14 = filter_assets_.filter_assets(category=False, file_path=var_13)
    assert var_14 is False
    var_15 = filter_assets_.filter_assets(
        category=var_10, min_value=var_9, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_15 is False
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_40():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    var_3 = lambda *args, **kwargs: False
    var_4 = filter_assets_.filter_assets(category=False, file_path=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets(category=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(category=var_4, min_value=())
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(
        status=var_4, location=var_0, max_value=var_0, file_path=var_3
    )
    assert var_7 is False
    var_8 = lambda *args, **kwargs: False
    var_9 = filter_assets_.filter_assets(category=False, file_path=var_8)
    assert var_9 is False
    var_10 = filter_assets_.filter_assets(category=var_9)
    assert var_10 is False
    var_11 = filter_assets_.filter_assets(category=var_9, min_value=())
    assert var_11 is False
    var_12 = lambda *args, **kwargs: False
    var_13 = filter_assets_.filter_assets(category=False, file_path=var_12)
    assert var_13 is False
    var_14 = filter_assets_.filter_assets_menu
    var_15 = filter_assets_.filter_assets(max_value=var_14)
    assert var_15 is False
    var_16 = filter_assets_.filter_assets(
        category=var_15, status=var_15, file_path=var_14
    )
    assert var_16 is False
    var_17 = filter_assets_.filter_assets_menu
    var_18 = filter_assets_.filter_assets(max_value=var_17)
    assert var_18 is False
    filter_assets_.filter_assets_menu(file_path=True)


@pytest.mark.xfail(strict=True)
def test_41():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    filter_assets_.filter_assets()
    var_4 = lambda *args, **kwargs: False
    var_5 = filter_assets_.filter_assets(category=False, file_path=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(
        category=var_1, min_value=var_0, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_6 is False
    var_7 = lambda *args, **kwargs: False
    var_8 = filter_assets_.filter_assets(category=False, file_path=var_7)
    assert var_8 is False
    var_9 = lambda *args, **kwargs: False
    var_10 = filter_assets_.filter_assets(category=False, file_path=var_9)
    assert var_10 is False
    var_11 = filter_assets_.filter_assets(category=var_10)
    assert var_11 is False
    var_12 = filter_assets_.filter_assets_menu
    var_13 = filter_assets_.filter_assets(max_value=var_12)
    assert var_13 is False
    var_14 = filter_assets_.filter_assets(min_value=True)
    assert var_14 is False
    var_15 = filter_assets_.filter_assets(
        status=var_10, min_value=var_7, file_path=-683.51
    )
    assert var_15 is False
    var_16 = filter_assets_.filter_assets_menu
    var_17 = filter_assets_.filter_assets(max_value=var_16)
    assert var_17 is False
    var_18 = filter_assets_.filter_assets(min_value=True)
    assert var_18 is False
    filter_assets_.filter_assets()
    var_20 = filter_assets_.filter_assets_menu
    var_21 = filter_assets_.filter_assets(max_value=var_20)
    assert var_21 is False
    var_22 = filter_assets_.filter_assets_menu
    var_23 = filter_assets_.filter_assets(max_value=var_22)
    assert var_23 is False
    var_24 = filter_assets_.filter_assets(min_value=True)
    assert var_24 is False
    var_25 = lambda *args, **kwargs: False
    var_26 = filter_assets_.filter_assets(category=False, file_path=var_25)
    assert var_26 is False
    var_27 = filter_assets_.filter_assets(category=var_26)
    assert var_27 is False
    var_28 = filter_assets_.filter_assets_menu
    var_29 = filter_assets_.filter_assets(max_value=var_28)
    assert var_29 is False
    var_30 = filter_assets_.filter_assets(
        category=var_29, status=var_29, file_path=var_28
    )
    assert var_30 is False
    var_31 = lambda *args, **kwargs: False
    var_32 = filter_assets_.filter_assets(category=False, file_path=var_31)
    assert var_32 is False
    var_33 = filter_assets_.filter_assets(category=var_32)
    assert var_33 is False
    var_34 = filter_assets_.filter_assets(category=var_32, min_value=())
    assert var_34 is False
    var_35 = filter_assets_.filter_assets_menu
    var_36 = filter_assets_.filter_assets(max_value=var_35)
    assert var_36 is False
    var_37 = lambda *args, **kwargs: False
    var_38 = filter_assets_.filter_assets(category=False, file_path=var_37)
    assert var_38 is False
    var_39 = lambda *args, **kwargs: False
    var_40 = filter_assets_.filter_assets(category=False, file_path=var_39)
    assert var_40 is False
    var_41 = filter_assets_.filter_assets(category=var_40)
    assert var_41 is False
    var_42 = filter_assets_.filter_assets(category=var_40, min_value=())
    assert var_42 is False
    var_43 = filter_assets_.filter_assets(max_value=[])
    assert var_43 is False
    var_44 = lambda *args, **kwargs: False
    var_45 = filter_assets_.filter_assets(category=False, file_path=var_44)
    assert var_45 is False
    filter_assets_.filter_assets_menu(file_path=(False,))


@pytest.mark.xfail(strict=True)
def test_42():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    filter_assets_.filter_assets()
    var_4 = lambda *args, **kwargs: False
    var_5 = filter_assets_.filter_assets(category=False, file_path=var_4)
    assert var_5 is False
    var_6 = lambda *args, **kwargs: False
    var_7 = filter_assets_.filter_assets(category=False, file_path=var_6)
    assert var_7 is False
    var_8 = filter_assets_.filter_assets(category=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets_menu
    var_10 = filter_assets_.filter_assets(max_value=var_9)
    assert var_10 is False
    var_11 = filter_assets_.filter_assets(min_value=True)
    assert var_11 is False
    var_12 = filter_assets_.filter_assets(
        status=var_7, min_value=var_4, file_path=-683.51
    )
    assert var_12 is False
    var_13 = filter_assets_.filter_assets_menu
    var_14 = filter_assets_.filter_assets(max_value=var_13)
    assert var_14 is False
    var_15 = filter_assets_.filter_assets(min_value=True)
    assert var_15 is False
    filter_assets_.filter_assets()
    var_17 = lambda *args, **kwargs: False
    var_18 = filter_assets_.filter_assets(category=False, file_path=var_17)
    assert var_18 is False
    var_19 = filter_assets_.filter_assets(
        category=var_14, min_value=var_13, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_19 is False
    var_20 = lambda *args, **kwargs: False
    var_21 = filter_assets_.filter_assets(category=False, file_path=var_20)
    assert var_21 is False
    var_22 = filter_assets_.filter_assets_menu
    var_23 = filter_assets_.filter_assets(max_value=var_22)
    assert var_23 is False
    var_24 = filter_assets_.filter_assets(min_value=True)
    assert var_24 is False
    var_25 = filter_assets_.filter_assets_menu
    var_26 = filter_assets_.filter_assets(max_value=var_25)
    assert var_26 is False
    var_27 = filter_assets_.filter_assets_menu
    var_28 = filter_assets_.filter_assets(max_value=var_27)
    assert var_28 is False
    var_29 = lambda *args, **kwargs: False
    var_30 = filter_assets_.filter_assets(category=False, file_path=var_29)
    assert var_30 is False
    var_31 = lambda *args, **kwargs: False
    var_32 = filter_assets_.filter_assets(category=False, file_path=var_31)
    assert var_32 is False
    var_33 = filter_assets_.filter_assets(category=var_32)
    assert var_33 is False
    var_34 = filter_assets_.filter_assets(category=var_32, min_value=())
    assert var_34 is False
    var_35 = filter_assets_.filter_assets(max_value=[])
    assert var_35 is False
    var_36 = lambda *args, **kwargs: False
    var_37 = filter_assets_.filter_assets(category=False, file_path=var_36)
    assert var_37 is False
    var_38 = filter_assets_.filter_assets(category=var_37)
    assert var_38 is False
    var_39 = filter_assets_.filter_assets(category=var_37, min_value=())
    assert var_39 is False
    var_40 = lambda *args, **kwargs: False
    var_41 = filter_assets_.filter_assets(category=False, file_path=var_40)
    assert var_41 is False
    var_42 = filter_assets_.filter_assets(category=var_41)
    assert var_42 is False
    var_43 = filter_assets_.filter_assets_menu
    var_44 = filter_assets_.filter_assets(max_value=var_43)
    assert var_44 is False
    var_45 = filter_assets_.filter_assets(min_value=True)
    assert var_45 is False
    var_46 = lambda *args, **kwargs: False
    var_47 = filter_assets_.filter_assets(category=False, file_path=var_46)
    assert var_47 is False
    var_48 = filter_assets_.filter_assets(category=var_47)
    assert var_48 is False
    var_49 = filter_assets_.filter_assets(category=var_47, min_value=())
    assert var_49 is False
    var_50 = filter_assets_.filter_assets(
        status=var_47, location=var_43, max_value=var_43, file_path=var_46
    )
    assert var_50 is False
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_43():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets_menu
    var_3 = filter_assets_.filter_assets(max_value=var_2)
    assert var_3 is False
    var_4 = filter_assets_.filter_assets_menu
    var_5 = filter_assets_.filter_assets(max_value=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(min_value=True)
    assert var_6 is False
    var_7 = filter_assets_.filter_assets_menu
    var_8 = filter_assets_.filter_assets(max_value=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets(category=var_8, status=var_8, file_path=var_7)
    assert var_9 is False
    var_10 = lambda *args, **kwargs: False
    var_11 = filter_assets_.filter_assets(category=False, file_path=var_10)
    assert var_11 is False
    var_12 = filter_assets_.filter_assets(category=var_11)
    assert var_12 is False
    var_13 = filter_assets_.filter_assets_menu
    var_14 = filter_assets_.filter_assets(max_value=var_13)
    assert var_14 is False
    var_15 = filter_assets_.filter_assets(min_value=True)
    assert var_15 is False
    var_16 = lambda *args, **kwargs: False
    var_17 = filter_assets_.filter_assets(category=False, file_path=var_16)
    assert var_17 is False
    var_18 = filter_assets_.filter_assets(category=var_17)
    assert var_18 is False
    var_19 = filter_assets_.filter_assets(category=var_17, min_value=())
    assert var_19 is False
    var_20 = filter_assets_.filter_assets(
        status=var_17, location=var_13, max_value=var_13, file_path=var_16
    )
    assert var_20 is False
    var_21 = lambda *args, **kwargs: False
    var_22 = filter_assets_.filter_assets(category=False, file_path=var_21)
    assert var_22 is False
    var_23 = filter_assets_.filter_assets(category=var_22)
    assert var_23 is False
    var_24 = filter_assets_.filter_assets(category=var_22, min_value=())
    assert var_24 is False
    var_25 = filter_assets_.filter_assets_menu
    var_26 = filter_assets_.filter_assets(max_value=var_25)
    assert var_26 is False
    var_27 = filter_assets_.filter_assets(min_value=True)
    assert var_27 is False
    filter_assets_.filter_assets()
    var_29 = lambda *args, **kwargs: False
    var_30 = filter_assets_.filter_assets(category=False, file_path=var_29)
    assert var_30 is False
    var_31 = filter_assets_.filter_assets(
        category=var_26, min_value=var_25, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_31 is False
    filter_assets_.filter_assets_menu(file_path=var_4)


def test_44():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    filter_assets_.filter_assets()
    var_4 = lambda *args, **kwargs: False
    var_5 = filter_assets_.filter_assets(category=False, file_path=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(
        category=var_1, min_value=var_0, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_6 is False
    var_7 = lambda *args, **kwargs: False
    var_8 = filter_assets_.filter_assets(category=False, file_path=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets_menu
    var_10 = filter_assets_.filter_assets(max_value=var_9)
    assert var_10 is False
    var_11 = lambda *args, **kwargs: False
    var_12 = filter_assets_.filter_assets(category=False, file_path=var_11)
    assert var_12 is False
    var_13 = lambda *args, **kwargs: False
    var_14 = filter_assets_.filter_assets(category=False, file_path=var_13)
    assert var_14 is False
    var_15 = filter_assets_.filter_assets(category=var_14)
    assert var_15 is False
    var_16 = filter_assets_.filter_assets(category=var_14, min_value=())
    assert var_16 is False
    var_17 = filter_assets_.filter_assets(max_value=[])
    assert var_17 is False
    var_18 = filter_assets_.filter_assets_menu
    var_19 = filter_assets_.filter_assets(max_value=var_18)
    assert var_19 is False
    var_20 = lambda *args, **kwargs: False
    var_21 = filter_assets_.filter_assets(category=False, file_path=var_20)
    assert var_21 is False
    var_22 = filter_assets_.filter_assets(category=var_21)
    assert var_22 is False
    var_23 = filter_assets_.filter_assets(category=var_21, min_value=())
    assert var_23 is False
    var_24 = filter_assets_.filter_assets(
        category=var_13, status={"_": -872.53}, min_value=b"\xa8\xc3\xe9\xfc"
    )
    assert var_24 is False


@pytest.mark.xfail(strict=True)
def test_45():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(category=var_1, status=var_1, file_path=var_0)
    assert var_2 is False
    var_3 = filter_assets_.filter_assets_menu
    var_4 = filter_assets_.filter_assets(max_value=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets(min_value=True)
    assert var_5 is False
    filter_assets_.filter_assets()
    var_7 = lambda *args, **kwargs: False
    var_8 = filter_assets_.filter_assets(category=False, file_path=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets(
        category=var_4, min_value=var_3, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_9 is False
    var_10 = filter_assets_.filter_assets_menu
    var_11 = filter_assets_.filter_assets(max_value=var_10)
    assert var_11 is False
    var_12 = lambda *args, **kwargs: False
    var_13 = filter_assets_.filter_assets(category=False, file_path=var_12)
    assert var_13 is False
    var_14 = lambda *args, **kwargs: False
    var_15 = filter_assets_.filter_assets(category=False, file_path=var_14)
    assert var_15 is False
    var_16 = filter_assets_.filter_assets(category=var_15)
    assert var_16 is False
    var_17 = filter_assets_.filter_assets(category=var_15, min_value=())
    assert var_17 is False
    var_18 = filter_assets_.filter_assets(max_value=[])
    assert var_18 is False
    var_19 = filter_assets_.filter_assets_menu
    var_20 = filter_assets_.filter_assets(max_value=var_19)
    assert var_20 is False
    var_21 = lambda *args, **kwargs: False
    var_22 = filter_assets_.filter_assets(category=False, file_path=var_21)
    assert var_22 is False
    var_23 = filter_assets_.filter_assets_menu
    var_24 = filter_assets_.filter_assets(max_value=var_23)
    assert var_24 is False
    var_25 = filter_assets_.filter_assets(min_value=True)
    assert var_25 is False
    filter_assets_.filter_assets()
    var_27 = lambda *args, **kwargs: False
    var_28 = filter_assets_.filter_assets(category=False, file_path=var_27)
    assert var_28 is False
    var_29 = filter_assets_.filter_assets(category=var_28)
    assert var_29 is False
    var_30 = filter_assets_.filter_assets(category=var_28, min_value=())
    assert var_30 is False
    var_31 = lambda *args, **kwargs: False
    var_32 = filter_assets_.filter_assets(category=False, file_path=var_31)
    assert var_32 is False
    var_33 = filter_assets_.filter_assets(category=var_32)
    assert var_33 is False
    var_34 = lambda *args, **kwargs: False
    var_35 = filter_assets_.filter_assets(category=False, file_path=var_34)
    assert var_35 is False
    var_36 = lambda *args, **kwargs: False
    var_37 = filter_assets_.filter_assets(category=False, file_path=var_36)
    assert var_37 is False
    var_38 = filter_assets_.filter_assets(category=var_37)
    assert var_38 is False
    var_39 = filter_assets_.filter_assets_menu
    var_40 = filter_assets_.filter_assets(max_value=var_39)
    assert var_40 is False
    var_41 = filter_assets_.filter_assets(min_value=True)
    assert var_41 is False
    var_42 = filter_assets_.filter_assets(
        status=var_37, min_value=var_34, file_path=-683.51
    )
    assert var_42 is False
    var_43 = filter_assets_.filter_assets_menu
    var_44 = filter_assets_.filter_assets(max_value=var_43)
    assert var_44 is False
    var_45 = filter_assets_.filter_assets(min_value=True)
    assert var_45 is False
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_46():
    filter_assets_.filter_assets_menu(
        file_path=b"\xb4\x19\xd6k,\x1c\x8a\x96\xde\xc3\xc4"
    )


@pytest.mark.xfail(strict=True)
def test_47():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    var_3 = lambda *args, **kwargs: False
    var_4 = filter_assets_.filter_assets(category=False, file_path=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets(category=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(category=var_4, min_value=())
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(
        status=var_4, location=var_0, max_value=var_0, file_path=var_3
    )
    assert var_7 is False
    var_8 = lambda *args, **kwargs: False
    var_9 = filter_assets_.filter_assets(category=False, file_path=var_8)
    assert var_9 is False
    var_10 = lambda *args, **kwargs: False
    var_11 = filter_assets_.filter_assets(category=False, file_path=var_10)
    assert var_11 is False
    var_12 = filter_assets_.filter_assets(category=var_11)
    assert var_12 is False
    var_13 = filter_assets_.filter_assets_menu
    var_14 = filter_assets_.filter_assets(max_value=var_13)
    assert var_14 is False
    var_15 = filter_assets_.filter_assets(min_value=True)
    assert var_15 is False
    var_16 = filter_assets_.filter_assets(
        status=var_11, min_value=var_8, file_path=-683.51
    )
    assert var_16 is False
    var_17 = filter_assets_.filter_assets_menu
    var_18 = filter_assets_.filter_assets(max_value=var_17)
    assert var_18 is False
    var_19 = filter_assets_.filter_assets(min_value=True)
    assert var_19 is False
    var_20 = filter_assets_.filter_assets_menu
    var_21 = filter_assets_.filter_assets(max_value=var_20)
    assert var_21 is False
    var_22 = lambda *args, **kwargs: False
    var_23 = filter_assets_.filter_assets(category=False, file_path=var_22)
    assert var_23 is False
    var_24 = lambda *args, **kwargs: False
    var_25 = filter_assets_.filter_assets(category=False, file_path=var_24)
    assert var_25 is False
    var_26 = filter_assets_.filter_assets(category=var_25)
    assert var_26 is False
    var_27 = filter_assets_.filter_assets(category=var_25, min_value=())
    assert var_27 is False
    var_28 = filter_assets_.filter_assets(max_value=[])
    assert var_28 is False
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_48():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(category=var_1)
    assert var_2 is False
    var_3 = filter_assets_.filter_assets_menu
    var_4 = filter_assets_.filter_assets(max_value=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets(min_value=True)
    assert var_5 is False
    filter_assets_.filter_assets()
    var_7 = lambda *args, **kwargs: False
    var_8 = filter_assets_.filter_assets(category=False, file_path=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets(
        category=var_4, min_value=var_3, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_9 is False
    var_10 = filter_assets_.filter_assets_menu
    var_11 = filter_assets_.filter_assets(max_value=var_10)
    assert var_11 is False
    var_12 = filter_assets_.filter_assets_menu
    var_13 = filter_assets_.filter_assets(max_value=var_12)
    assert var_13 is False
    var_14 = filter_assets_.filter_assets(min_value=True)
    assert var_14 is False
    filter_assets_.filter_assets()
    var_16 = filter_assets_.filter_assets_menu
    var_17 = filter_assets_.filter_assets(max_value=var_16)
    assert var_17 is False
    var_18 = lambda *args, **kwargs: False
    var_19 = filter_assets_.filter_assets(category=False, file_path=var_18)
    assert var_19 is False
    var_20 = lambda *args, **kwargs: False
    var_21 = filter_assets_.filter_assets(category=False, file_path=var_20)
    assert var_21 is False
    var_22 = filter_assets_.filter_assets(category=var_21)
    assert var_22 is False
    var_23 = filter_assets_.filter_assets(category=var_21, min_value=())
    assert var_23 is False
    var_24 = filter_assets_.filter_assets(max_value=[])
    assert var_24 is False
    var_25 = filter_assets_.filter_assets_menu
    var_26 = filter_assets_.filter_assets(max_value=var_25)
    assert var_26 is False
    var_27 = filter_assets_.filter_assets(min_value=True)
    assert var_27 is False
    var_28 = filter_assets_.filter_assets_menu
    var_29 = filter_assets_.filter_assets(max_value=var_28)
    assert var_29 is False
    var_30 = filter_assets_.filter_assets(min_value=True)
    assert var_30 is False
    var_31 = lambda *args, **kwargs: False
    var_32 = filter_assets_.filter_assets(category=False, file_path=var_31)
    assert var_32 is False
    var_33 = filter_assets_.filter_assets(category=var_32)
    assert var_33 is False
    var_34 = filter_assets_.filter_assets(category=var_32, min_value=())
    assert var_34 is False
    var_35 = filter_assets_.filter_assets(
        status=var_32, location=var_28, max_value=var_28, file_path=var_31
    )
    assert var_35 is False
    filter_assets_.filter_assets_menu()


def test_49():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    var_3 = lambda *args, **kwargs: False
    var_4 = filter_assets_.filter_assets(category=False, file_path=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets(category=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(category=var_4, min_value=())
    assert var_6 is False
    var_7 = filter_assets_.filter_assets(
        status=var_4, location=var_0, max_value=var_0, file_path=var_3
    )
    assert var_7 is False
    var_8 = filter_assets_.filter_assets_menu
    var_9 = filter_assets_.filter_assets(max_value=var_8)
    assert var_9 is False
    var_10 = filter_assets_.filter_assets(min_value=True)
    assert var_10 is False
    filter_assets_.filter_assets()
    var_12 = lambda *args, **kwargs: False
    var_13 = filter_assets_.filter_assets(category=False, file_path=var_12)
    assert var_13 is False
    var_14 = lambda *args, **kwargs: False
    var_15 = filter_assets_.filter_assets(category=False, file_path=var_14)
    assert var_15 is False
    var_16 = filter_assets_.filter_assets(category=var_15)
    assert var_16 is False
    var_17 = filter_assets_.filter_assets_menu
    var_18 = filter_assets_.filter_assets(max_value=var_17)
    assert var_18 is False
    var_19 = filter_assets_.filter_assets(min_value=True)
    assert var_19 is False
    var_20 = filter_assets_.filter_assets(
        status=var_15, min_value=var_12, file_path=-683.51
    )
    assert var_20 is False
    var_21 = filter_assets_.filter_assets_menu
    var_22 = filter_assets_.filter_assets(max_value=var_21)
    assert var_22 is False
    var_23 = lambda *args, **kwargs: False
    var_24 = filter_assets_.filter_assets(category=False, file_path=var_23)
    assert var_24 is False
    var_25 = filter_assets_.filter_assets(category=var_24)
    assert var_25 is False
    var_26 = lambda *args, **kwargs: False
    var_27 = filter_assets_.filter_assets(category=False, file_path=var_26)
    assert var_27 is False
    var_28 = filter_assets_.filter_assets_menu
    var_29 = filter_assets_.filter_assets(max_value=var_28)
    assert var_29 is False
    var_30 = lambda *args, **kwargs: False
    var_31 = filter_assets_.filter_assets(category=False, file_path=var_30)
    assert var_31 is False
    var_32 = lambda *args, **kwargs: False
    var_33 = filter_assets_.filter_assets(category=False, file_path=var_32)
    assert var_33 is False
    var_34 = filter_assets_.filter_assets(category=var_33)
    assert var_34 is False
    var_35 = filter_assets_.filter_assets(category=var_33, min_value=())
    assert var_35 is False
    var_36 = filter_assets_.filter_assets(max_value=[])
    assert var_36 is False
    var_37 = filter_assets_.filter_assets_menu
    var_38 = filter_assets_.filter_assets(max_value=var_37)
    assert var_38 is False
    var_39 = filter_assets_.filter_assets(min_value=True)
    assert var_39 is False
    filter_assets_.filter_assets()
    var_41 = lambda *args, **kwargs: False
    var_42 = filter_assets_.filter_assets(category=False, file_path=var_41)
    assert var_42 is False
    var_43 = filter_assets_.filter_assets(
        category=var_38, min_value=var_37, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_43 is False
    var_44 = filter_assets_.filter_assets_menu
    var_45 = filter_assets_.filter_assets(max_value=var_44)
    assert var_45 is False
    var_46 = filter_assets_.filter_assets(
        category=var_45, status=var_45, file_path=var_44
    )
    assert var_46 is False
    var_47 = filter_assets_.filter_assets(min_value=var_23)
    assert var_47 is False


@pytest.mark.xfail(strict=True)
def test_50():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    var_3 = filter_assets_.filter_assets_menu
    var_4 = filter_assets_.filter_assets(max_value=var_3)
    assert var_4 is False
    var_5 = filter_assets_.filter_assets(category=var_4, status=var_4, file_path=var_3)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets_menu
    var_7 = filter_assets_.filter_assets(max_value=var_6)
    assert var_7 is False
    var_8 = filter_assets_.filter_assets(min_value=True)
    assert var_8 is False
    var_9 = lambda *args, **kwargs: False
    var_10 = filter_assets_.filter_assets(category=False, file_path=var_9)
    assert var_10 is False
    var_11 = filter_assets_.filter_assets(category=var_10)
    assert var_11 is False
    var_12 = filter_assets_.filter_assets(category=var_10, min_value=())
    assert var_12 is False
    var_13 = filter_assets_.filter_assets(
        status=var_10, location=var_6, max_value=var_6, file_path=var_9
    )
    assert var_13 is False
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_51():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(min_value=True)
    assert var_2 is False
    filter_assets_.filter_assets()
    var_4 = filter_assets_.filter_assets_menu
    var_5 = filter_assets_.filter_assets(max_value=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(category=var_5, status=var_5, file_path=var_4)
    assert var_6 is False
    var_7 = filter_assets_.filter_assets_menu
    var_8 = filter_assets_.filter_assets(max_value=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets(min_value=True)
    assert var_9 is False
    filter_assets_.filter_assets()
    var_11 = lambda *args, **kwargs: False
    var_12 = filter_assets_.filter_assets(category=False, file_path=var_11)
    assert var_12 is False
    var_13 = filter_assets_.filter_assets(
        category=var_8, min_value=var_7, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_13 is False
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = filter_assets_.filter_assets_menu
    var_1 = filter_assets_.filter_assets(max_value=var_0)
    assert var_1 is False
    filter_assets_.filter_assets_menu()


@pytest.mark.xfail(strict=True)
def test_53():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(category=var_1)
    assert var_2 is False
    var_3 = filter_assets_.filter_assets(category=var_1, min_value=())
    assert var_3 is False
    var_4 = filter_assets_.filter_assets_menu
    var_5 = filter_assets_.filter_assets(max_value=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(category=var_5, status=var_5, file_path=var_4)
    assert var_6 is False
    var_7 = filter_assets_.filter_assets_menu
    var_8 = filter_assets_.filter_assets(max_value=var_7)
    assert var_8 is False
    var_9 = lambda *args, **kwargs: False
    var_10 = filter_assets_.filter_assets(category=False, file_path=var_9)
    assert var_10 is False
    var_11 = lambda *args, **kwargs: False
    var_12 = filter_assets_.filter_assets(category=False, file_path=var_11)
    assert var_12 is False
    var_13 = filter_assets_.filter_assets(category=var_12)
    assert var_13 is False
    var_14 = filter_assets_.filter_assets(category=var_12, min_value=())
    assert var_14 is False
    var_15 = filter_assets_.filter_assets(max_value=[])
    assert var_15 is False
    var_16 = lambda *args, **kwargs: False
    var_17 = filter_assets_.filter_assets(category=False, file_path=var_16)
    assert var_17 is False
    var_18 = lambda *args, **kwargs: False
    var_19 = filter_assets_.filter_assets(category=False, file_path=var_18)
    assert var_19 is False
    var_20 = lambda *args, **kwargs: False
    var_21 = filter_assets_.filter_assets(category=False, file_path=var_20)
    assert var_21 is False
    var_22 = filter_assets_.filter_assets(category=var_21)
    assert var_22 is False
    var_23 = filter_assets_.filter_assets_menu
    var_24 = filter_assets_.filter_assets(max_value=var_23)
    assert var_24 is False
    var_25 = filter_assets_.filter_assets(min_value=True)
    assert var_25 is False
    var_26 = filter_assets_.filter_assets(
        status=var_21, min_value=var_18, file_path=-683.51
    )
    assert var_26 is False
    var_27 = filter_assets_.filter_assets_menu
    var_28 = filter_assets_.filter_assets(max_value=var_27)
    assert var_28 is False
    var_29 = filter_assets_.filter_assets(min_value=True)
    assert var_29 is False
    filter_assets_.filter_assets()
    var_31 = lambda *args, **kwargs: False
    var_32 = filter_assets_.filter_assets(category=False, file_path=var_31)
    assert var_32 is False
    var_33 = filter_assets_.filter_assets(
        category=var_28, min_value=var_27, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_33 is False
    filter_assets_.filter_assets_menu()


def test_54():
    var_0 = lambda *args, **kwargs: False
    var_1 = filter_assets_.filter_assets(category=False, file_path=var_0)
    assert var_1 is False
    var_2 = filter_assets_.filter_assets(category=var_1)
    assert var_2 is False
    var_3 = filter_assets_.filter_assets(category=var_1, min_value=())
    assert var_3 is False
    var_4 = lambda *args, **kwargs: False
    var_5 = filter_assets_.filter_assets(category=False, file_path=var_4)
    assert var_5 is False
    var_6 = filter_assets_.filter_assets(category=var_5)
    assert var_6 is False
    var_7 = lambda *args, **kwargs: False
    var_8 = filter_assets_.filter_assets(category=False, file_path=var_7)
    assert var_8 is False
    var_9 = filter_assets_.filter_assets_menu
    var_10 = filter_assets_.filter_assets(max_value=var_9)
    assert var_10 is False
    var_11 = filter_assets_.filter_assets(
        category=var_10, status=var_10, file_path=var_9
    )
    assert var_11 is False
    var_12 = lambda *args, **kwargs: False
    var_13 = filter_assets_.filter_assets(category=False, file_path=var_12)
    assert var_13 is False
    var_14 = lambda *args, **kwargs: False
    var_15 = filter_assets_.filter_assets(category=False, file_path=var_14)
    assert var_15 is False
    var_16 = filter_assets_.filter_assets(category=var_15)
    assert var_16 is False
    var_17 = filter_assets_.filter_assets_menu
    var_18 = filter_assets_.filter_assets(max_value=var_17)
    assert var_18 is False
    var_19 = filter_assets_.filter_assets(min_value=True)
    assert var_19 is False
    var_20 = filter_assets_.filter_assets(
        status=var_15, min_value=var_12, file_path=-683.51
    )
    assert var_20 is False
    var_21 = filter_assets_.filter_assets_menu
    var_22 = filter_assets_.filter_assets(max_value=var_21)
    assert var_22 is False
    var_23 = filter_assets_.filter_assets(min_value=True)
    assert var_23 is False
    filter_assets_.filter_assets()
    var_25 = lambda *args, **kwargs: False
    var_26 = filter_assets_.filter_assets(category=False, file_path=var_25)
    assert var_26 is False
    var_27 = filter_assets_.filter_assets(
        category=var_22, min_value=var_21, max_value=complex(-2707.82351, -1620.7)
    )
    assert var_27 is False
    var_28 = filter_assets_.filter_assets_menu
    var_29 = filter_assets_.filter_assets(max_value=var_28)
    assert var_29 is False
    var_30 = filter_assets_.filter_assets(location=var_0, file_path=var_25)
    assert var_30 is False
