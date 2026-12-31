#  This file was automatically generated using Pynguin.

import pytest
import sys
import src.export_assets

export_assets_ = sys.modules["src.export_assets"]


def test_0():
    var_0 = bool
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(file_name=744.52, replace=var_0)
    assert var_1 is False


def test_1():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False


def test_2():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False


def test_3():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False


def test_4():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = export_assets_.export_assets(file_name=var_0)
    assert var_6 is False


def test_5():
    var_0 = bool
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(file_name=744.52, replace=var_0)
    assert var_1 is False
    var_2 = object
    var_3 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    assert var_3 is False
    var_4 = lambda *args, **kwargs: False
    var_5 = export_assets_.export_assets(file_name=var_4, file_path=(2928.18, False))
    assert var_5 is False


def test_6():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = export_assets_.export_assets(file_name=var_0)
    assert var_6 is False
    var_7 = bool
    var_8 = export_assets_.export_assets(file_name=744.52, replace=var_7)
    assert var_8 is False
    var_9 = object
    var_10 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    assert var_10 is False
    var_11 = lambda *args, **kwargs: False
    var_12 = export_assets_.export_assets(file_name=var_11, file_path=(2928.18, False))
    assert var_12 is False
    var_13 = object
    var_14 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_13
    )
    assert var_14 is False
    var_15 = export_assets_.export_assets(file_name=var_13)
    assert var_15 is False
    var_16 = bool
    var_17 = export_assets_.export_assets(file_name=744.52, replace=var_16)
    assert var_17 is False
    var_18 = export_assets_.export_assets(file_name=201.28)
    assert var_18 is False
    var_19 = object
    var_20 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_19
    )
    assert var_20 is False
    var_21 = export_assets_.export_assets(
        file_name=var_1, fields=var_12, file_path=var_9
    )
    assert var_21 is False


def test_7():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = set
    var_7 = export_assets_.export_assets(file_name=var_6)
    assert var_7 is False


def test_8():
    var_0 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_0 is False
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'


def test_9():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = object
    var_3 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    assert var_3 is False
    var_4 = export_assets_.export_assets(file_name=var_2)
    assert var_4 is False
    var_5 = bool
    var_6 = export_assets_.export_assets(file_name=744.52, replace=var_5)
    assert var_6 is False
    var_7 = export_assets_.export_assets(file_name=201.28)
    assert var_7 is False
    var_8 = bool
    var_9 = export_assets_.export_assets(file_name=744.52, replace=var_8)
    assert var_9 is False
    var_10 = object
    var_11 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_10
    )
    assert var_11 is False
    var_12 = lambda *args, **kwargs: False
    var_13 = export_assets_.export_assets(file_name=var_12, file_path=(2928.18, False))
    assert var_13 is False
    var_14 = object
    var_15 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_14
    )
    assert var_15 is False
    var_16 = export_assets_.export_assets(file_name=var_14)
    assert var_16 is False
    var_17 = object
    var_18 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_17
    )
    assert var_18 is False
    var_19 = export_assets_.export_assets(file_name=var_17)
    assert var_19 is False
    var_20 = bool
    var_21 = export_assets_.export_assets(file_name=744.52, replace=var_20)
    assert var_21 is False
    var_22 = export_assets_.export_assets(file_name=201.28)
    assert var_22 is False
    var_23 = export_assets_.export_assets(file_name=var_17)
    assert var_23 is False
    var_24 = object
    var_25 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_24
    )
    assert var_25 is False
    var_26 = export_assets_.export_assets(file_name=var_24)
    assert var_26 is False
    var_27 = bool
    var_28 = export_assets_.export_assets(file_name=744.52, replace=var_27)
    assert var_28 is False
    var_29 = export_assets_.export_assets(file_name=201.28)
    assert var_29 is False
    var_30 = set
    var_31 = export_assets_.export_assets(file_name=var_30)
    assert var_31 is False
    var_32 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_32 is False
    var_33 = export_assets_.export_assets(
        file_name=complex(-410.1727, 321.2), fields=True
    )
    assert var_33 is False


def test_10():
    var_0 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_0 is False
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = bool
    var_2 = export_assets_.export_assets(file_name=744.52, replace=var_1)
    assert var_2 is False
    var_3 = object
    var_4 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_3
    )
    assert var_4 is False
    var_5 = lambda *args, **kwargs: False
    var_6 = export_assets_.export_assets(file_name=var_5, file_path=(2928.18, False))
    assert var_6 is False
    var_7 = bool
    var_8 = export_assets_.export_assets(file_name=744.52, replace=var_7)
    assert var_8 is False
    var_9 = object
    var_10 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    assert var_10 is False
    var_11 = export_assets_.export_assets(file_name=var_9)
    assert var_11 is False
    var_12 = bool
    var_13 = export_assets_.export_assets(file_name=744.52, replace=var_12)
    assert var_13 is False
    var_14 = export_assets_.export_assets(file_name=201.28)
    assert var_14 is False
    var_15 = export_assets_.export_assets(file_name=var_2)
    assert var_15 is False


def test_11():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = set
    var_7 = export_assets_.export_assets(file_name=var_6)
    assert var_7 is False
    var_8 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_8 is False
    var_9 = bool
    var_10 = export_assets_.export_assets(file_name=744.52, replace=var_9)
    assert var_10 is False
    var_11 = export_assets_.export_assets(file_name=var_9, replace=var_2)
    assert var_11 is False


def test_12():
    var_0 = bool
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(file_name=744.52, replace=var_0)
    assert var_1 is False
    var_2 = bool
    var_3 = export_assets_.export_assets(file_name=744.52, replace=var_2)
    assert var_3 is False
    var_4 = object
    var_5 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    assert var_5 is False
    var_6 = lambda *args, **kwargs: False
    var_7 = export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    assert var_7 is False
    var_8 = object
    var_9 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    assert var_9 is False
    var_10 = export_assets_.export_assets(file_name=var_8)
    assert var_10 is False
    var_11 = bool
    var_12 = export_assets_.export_assets(file_name=744.52, replace=var_11)
    assert var_12 is False
    var_13 = export_assets_.export_assets(file_name=201.28)
    assert var_13 is False
    var_14 = export_assets_.export_assets(file_name=var_8)
    assert var_14 is False
    var_15 = export_assets_.export_assets(
        file_name={
            "category": "8en.;BYvcCm%",
            "That file already exists, replace it? (y/n): ": -2664,
            "r": 835,
        }
    )
    assert var_15 is False


def test_13():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = bool
    var_7 = export_assets_.export_assets(file_name=744.52, replace=var_6)
    assert var_7 is False
    var_8 = object
    var_9 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    assert var_9 is False
    var_10 = lambda *args, **kwargs: False
    var_11 = export_assets_.export_assets(file_name=var_10, file_path=(2928.18, False))
    assert var_11 is False
    var_12 = object
    var_13 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_12
    )
    assert var_13 is False
    var_14 = export_assets_.export_assets(file_name=var_12)
    assert var_14 is False
    var_15 = object
    var_16 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_15
    )
    assert var_16 is False
    var_17 = export_assets_.export_assets(file_name=var_15)
    assert var_17 is False
    var_18 = bool
    var_19 = export_assets_.export_assets(file_name=744.52, replace=var_18)
    assert var_19 is False
    var_20 = export_assets_.export_assets(file_name=201.28)
    assert var_20 is False
    var_21 = export_assets_.export_assets(file_name=var_15)
    assert var_21 is False
    var_22 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_22 is False
    var_23 = bool
    var_24 = export_assets_.export_assets(file_name=744.52, replace=var_23)
    assert var_24 is False
    var_25 = object
    var_26 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_25
    )
    assert var_26 is False
    var_27 = export_assets_.export_assets(file_name=var_25)
    assert var_27 is False
    var_28 = bool
    var_29 = export_assets_.export_assets(file_name=744.52, replace=var_28)
    assert var_29 is False
    var_30 = export_assets_.export_assets(file_name=201.28)
    assert var_30 is False
    var_31 = set
    var_32 = export_assets_.export_assets(file_name=var_31)
    assert var_32 is False
    var_33 = export_assets_.export_assets(file_name=var_16, file_path=var_0)
    assert var_33 is False


def test_14():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = bool
    var_3 = export_assets_.export_assets(file_name=744.52, replace=var_2)
    assert var_3 is False
    var_4 = object
    var_5 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    assert var_5 is False
    var_6 = export_assets_.export_assets(file_name=var_4)
    assert var_6 is False
    var_7 = bool
    var_8 = export_assets_.export_assets(file_name=744.52, replace=var_7)
    assert var_8 is False
    var_9 = export_assets_.export_assets(file_name=201.28)
    assert var_9 is False
    var_10 = export_assets_.export_assets(file_name=var_4)
    assert var_10 is False
    var_11 = export_assets_.export_assets(file_name=var_7)
    assert var_11 is False


def test_15():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = bool
    var_3 = export_assets_.export_assets(file_name=744.52, replace=var_2)
    assert var_3 is False
    var_4 = object
    var_5 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    assert var_5 is False
    var_6 = lambda *args, **kwargs: False
    var_7 = export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    assert var_7 is False
    var_8 = export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    assert var_8 is False


def test_16():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = bool
    var_3 = export_assets_.export_assets(file_name=744.52, replace=var_2)
    assert var_3 is False
    var_4 = object
    var_5 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    assert var_5 is False
    var_6 = lambda *args, **kwargs: False
    var_7 = export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    assert var_7 is False
    var_8 = export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    assert var_8 is False
    var_9 = bool
    var_10 = export_assets_.export_assets(file_name=744.52, replace=var_9)
    assert var_10 is False
    var_11 = object
    var_12 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_11
    )
    assert var_12 is False
    var_13 = lambda *args, **kwargs: False
    var_14 = export_assets_.export_assets(file_name=var_13, file_path=(2928.18, False))
    assert var_14 is False
    var_15 = export_assets_.export_assets(file_name=-1180)
    assert var_15 is False


def test_17():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = bool
    var_3 = export_assets_.export_assets(file_name=744.52, replace=var_2)
    assert var_3 is False
    var_4 = object
    var_5 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    assert var_5 is False
    var_6 = lambda *args, **kwargs: False
    var_7 = export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    assert var_7 is False
    var_8 = export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    assert var_8 is False
    var_9 = object
    var_10 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    assert var_10 is False
    var_11 = export_assets_.export_assets(file_name=var_9)
    assert var_11 is False
    var_12 = bool
    var_13 = export_assets_.export_assets(file_name=744.52, replace=var_12)
    assert var_13 is False
    var_14 = export_assets_.export_assets(file_name=201.28)
    assert var_14 is False
    var_15 = set
    var_16 = export_assets_.export_assets(file_name=var_15)
    assert var_16 is False
    var_17 = object
    var_18 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_17
    )
    assert var_18 is False
    var_19 = export_assets_.export_assets(file_name=var_17)
    assert var_19 is False
    var_20 = bool
    var_21 = export_assets_.export_assets(file_name=744.52, replace=var_20)
    assert var_21 is False
    var_22 = object
    var_23 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_22
    )
    assert var_23 is False
    var_24 = lambda *args, **kwargs: False
    var_25 = export_assets_.export_assets(file_name=var_24, file_path=(2928.18, False))
    assert var_25 is False
    var_26 = object
    var_27 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_26
    )
    assert var_27 is False
    var_28 = export_assets_.export_assets(file_name=var_26)
    assert var_28 is False
    var_29 = bool
    var_30 = export_assets_.export_assets(file_name=744.52, replace=var_29)
    assert var_30 is False
    var_31 = export_assets_.export_assets(file_name=201.28)
    assert var_31 is False
    var_32 = object
    var_33 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_32
    )
    assert var_33 is False
    var_34 = object
    var_35 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_34
    )
    assert var_35 is False
    var_36 = export_assets_.export_assets(file_name=var_34)
    assert var_36 is False
    var_37 = bool
    var_38 = export_assets_.export_assets(file_name=744.52, replace=var_37)
    assert var_38 is False
    var_39 = export_assets_.export_assets(file_name=201.28)
    assert var_39 is False
    var_40 = export_assets_.export_assets(file_name=var_34)
    assert var_40 is False
    var_41 = export_assets_.export_assets(file_name={"y": 4})
    assert var_41 is False


def test_18():
    var_0 = bool
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(file_name=744.52, replace=var_0)
    assert var_1 is False
    var_2 = object
    var_3 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    assert var_3 is False
    var_4 = object
    var_5 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    assert var_5 is False
    var_6 = export_assets_.export_assets(file_name=var_4)
    assert var_6 is False
    var_7 = bool
    var_8 = export_assets_.export_assets(file_name=744.52, replace=var_7)
    assert var_8 is False
    var_9 = export_assets_.export_assets(file_name=201.28)
    assert var_9 is False
    var_10 = object
    var_11 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_10
    )
    assert var_11 is False
    var_12 = export_assets_.export_assets(file_name=var_10)
    assert var_12 is False
    var_13 = bool
    var_14 = export_assets_.export_assets(file_name=744.52, replace=var_13)
    assert var_14 is False
    var_15 = export_assets_.export_assets(file_name=201.28)
    assert var_15 is False
    var_16 = set
    var_17 = export_assets_.export_assets(file_name=var_16)
    assert var_17 is False
    var_18 = object
    var_19 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_18
    )
    assert var_19 is False
    var_20 = export_assets_.export_assets(file_name=var_18)
    assert var_20 is False
    var_21 = object
    var_22 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_21
    )
    assert var_22 is False
    var_23 = bool
    var_24 = export_assets_.export_assets(file_name=744.52, replace=var_23)
    assert var_24 is False
    var_25 = object
    var_26 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_25
    )
    assert var_26 is False
    var_27 = lambda *args, **kwargs: False
    var_28 = export_assets_.export_assets(file_name=var_27, file_path=(2928.18, False))
    assert var_28 is False
    var_29 = export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    assert var_29 is False
    var_30 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_30 is False
    var_31 = bool
    var_32 = export_assets_.export_assets(file_name=744.52, replace=var_31)
    assert var_32 is False
    var_33 = object
    var_34 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_33
    )
    assert var_34 is False
    var_35 = lambda *args, **kwargs: False
    var_36 = export_assets_.export_assets(file_name=var_35, file_path=(2928.18, False))
    assert var_36 is False
    var_37 = object
    var_38 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_37
    )
    assert var_38 is False
    var_39 = export_assets_.export_assets(file_name=var_37)
    assert var_39 is False
    var_40 = bool
    var_41 = export_assets_.export_assets(file_name=744.52, replace=var_40)
    assert var_41 is False
    var_42 = export_assets_.export_assets(file_name=201.28)
    assert var_42 is False
    var_43 = export_assets_.export_assets(file_name=var_37)
    assert var_43 is False
    var_44 = export_assets_.export_assets(file_name=var_37)
    assert var_44 is False


def test_19():
    var_0 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_0 is False
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = object
    var_2 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_1
    )
    assert var_2 is False
    var_3 = export_assets_.export_assets(file_name=var_1)
    assert var_3 is False
    var_4 = bool
    var_5 = export_assets_.export_assets(file_name=744.52, replace=var_4)
    assert var_5 is False
    var_6 = export_assets_.export_assets(file_name=201.28)
    assert var_6 is False
    var_7 = bool
    var_8 = export_assets_.export_assets(file_name=744.52, replace=var_7)
    assert var_8 is False
    var_9 = object
    var_10 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    assert var_10 is False
    var_11 = lambda *args, **kwargs: False
    var_12 = export_assets_.export_assets(file_name=var_11, file_path=(2928.18, False))
    assert var_12 is False
    var_13 = object
    var_14 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_13
    )
    assert var_14 is False
    var_15 = object
    var_16 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_15
    )
    assert var_16 is False
    var_17 = export_assets_.export_assets(file_name=var_15)
    assert var_17 is False
    var_18 = bool
    var_19 = export_assets_.export_assets(file_name=744.52, replace=var_18)
    assert var_19 is False
    var_20 = export_assets_.export_assets(file_name=201.28)
    assert var_20 is False
    var_21 = export_assets_.export_assets(file_name=var_15)
    assert var_21 is False
    var_22 = object
    var_23 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_22
    )
    assert var_23 is False
    var_24 = export_assets_.export_assets(file_name=var_22)
    assert var_24 is False
    var_25 = bool
    var_26 = export_assets_.export_assets(file_name=744.52, replace=var_25)
    assert var_26 is False
    var_27 = export_assets_.export_assets(file_name=201.28)
    assert var_27 is False
    var_28 = set
    var_29 = export_assets_.export_assets(file_name=var_28)
    assert var_29 is False
    var_30 = object
    var_31 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_30
    )
    assert var_31 is False
    var_32 = bool
    var_33 = export_assets_.export_assets(file_name=744.52, replace=var_32)
    assert var_33 is False
    var_34 = object
    var_35 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_34
    )
    assert var_35 is False
    var_36 = lambda *args, **kwargs: False
    var_37 = export_assets_.export_assets(file_name=var_36, file_path=(2928.18, False))
    assert var_37 is False
    var_38 = export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    assert var_38 is False
    var_39 = object
    var_40 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_39
    )
    assert var_40 is False
    var_41 = export_assets_.export_assets(file_name=var_39)
    assert var_41 is False
    var_42 = export_assets_.export_assets(file_name=var_31)
    assert var_42 is False


def test_20():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = object
    var_3 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    assert var_3 is False
    var_4 = bool
    var_5 = export_assets_.export_assets(file_name=744.52, replace=var_4)
    assert var_5 is False
    var_6 = object
    var_7 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_6
    )
    assert var_7 is False
    var_8 = lambda *args, **kwargs: False
    var_9 = export_assets_.export_assets(file_name=var_8, file_path=(2928.18, False))
    assert var_9 is False
    var_10 = export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    assert var_10 is False
    var_11 = object
    var_12 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_11
    )
    assert var_12 is False
    var_13 = export_assets_.export_assets(file_name=var_11)
    assert var_13 is False
    var_14 = bool
    var_15 = export_assets_.export_assets(file_name=744.52, replace=var_14)
    assert var_15 is False
    var_16 = export_assets_.export_assets(file_name=201.28)
    assert var_16 is False
    var_17 = bool
    var_18 = export_assets_.export_assets(file_name=744.52, replace=var_17)
    assert var_18 is False
    var_19 = object
    var_20 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_19
    )
    assert var_20 is False
    var_21 = export_assets_.export_assets(file_name=var_19)
    assert var_21 is False
    var_22 = object
    var_23 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_22
    )
    assert var_23 is False
    var_24 = export_assets_.export_assets(file_name=var_22)
    assert var_24 is False
    var_25 = bool
    var_26 = export_assets_.export_assets(file_name=744.52, replace=var_25)
    assert var_26 is False
    var_27 = export_assets_.export_assets(file_name=201.28)
    assert var_27 is False
    var_28 = set
    var_29 = export_assets_.export_assets(file_name=var_28)
    assert var_29 is False
    var_30 = object
    var_31 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_30
    )
    assert var_31 is False
    var_32 = export_assets_.export_assets(file_name=var_30)
    assert var_32 is False
    var_33 = bool
    var_34 = export_assets_.export_assets(file_name=744.52, replace=var_33)
    assert var_34 is False
    var_35 = export_assets_.export_assets(file_name=201.28)
    assert var_35 is False
    var_36 = export_assets_.export_assets(file_name=var_30)
    assert var_36 is False
    var_37 = export_assets_.export_assets(file_name=var_15, file_path=var_33)
    assert var_37 is False


def test_21():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = set
    var_7 = export_assets_.export_assets(file_name=var_6)
    assert var_7 is False
    var_8 = object
    var_9 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    assert var_9 is False
    var_10 = export_assets_.export_assets(file_name=var_8)
    assert var_10 is False
    var_11 = bool
    var_12 = export_assets_.export_assets(file_name=744.52, replace=var_11)
    assert var_12 is False
    var_13 = export_assets_.export_assets(file_name=201.28)
    assert var_13 is False
    var_14 = export_assets_.export_assets(file_name=var_8)
    assert var_14 is False
    var_15 = object
    var_16 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_15
    )
    assert var_16 is False
    var_17 = export_assets_.export_assets(file_name=var_15)
    assert var_17 is False
    var_18 = bool
    var_19 = export_assets_.export_assets(file_name=744.52, replace=var_18)
    assert var_19 is False
    var_20 = export_assets_.export_assets(file_name=var_10)
    assert var_20 is False


def test_22():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = bool
    var_7 = export_assets_.export_assets(file_name=744.52, replace=var_6)
    assert var_7 is False
    var_8 = object
    var_9 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    assert var_9 is False
    var_10 = lambda *args, **kwargs: False
    var_11 = export_assets_.export_assets(file_name=var_10, file_path=(2928.18, False))
    assert var_11 is False
    var_12 = object
    var_13 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_12
    )
    assert var_13 is False
    var_14 = export_assets_.export_assets(file_name=var_12)
    assert var_14 is False
    var_15 = bool
    var_16 = export_assets_.export_assets(file_name=744.52, replace=var_15)
    assert var_16 is False
    var_17 = export_assets_.export_assets(file_name=201.28)
    assert var_17 is False
    var_18 = export_assets_.export_assets(file_name=var_12)
    assert var_18 is False
    var_19 = object
    var_20 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_19
    )
    assert var_20 is False
    var_21 = export_assets_.export_assets(
        file_name=b"\xadU\xaa\x0c\x16\x9d\x98<\xb6Z4", replace=var_17, file_path=var_12
    )
    assert var_21 is False


def test_23():
    var_0 = bool
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(file_name=744.52, replace=var_0)
    assert var_1 is False
    var_2 = object
    var_3 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    assert var_3 is False
    var_4 = object
    var_5 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    assert var_5 is False
    var_6 = export_assets_.export_assets(file_name=var_4)
    assert var_6 is False
    var_7 = bool
    var_8 = export_assets_.export_assets(file_name=744.52, replace=var_7)
    assert var_8 is False
    var_9 = export_assets_.export_assets(file_name=201.28)
    assert var_9 is False
    var_10 = export_assets_.export_assets(file_name=var_4)
    assert var_10 is False
    var_11 = object
    var_12 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_11
    )
    assert var_12 is False
    var_13 = export_assets_.export_assets(file_name=var_11)
    assert var_13 is False
    var_14 = object
    var_15 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_14
    )
    assert var_15 is False
    var_16 = bool
    var_17 = export_assets_.export_assets(file_name=744.52, replace=var_16)
    assert var_17 is False
    var_18 = object
    var_19 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_18
    )
    assert var_19 is False
    var_20 = lambda *args, **kwargs: False
    var_21 = export_assets_.export_assets(file_name=var_20, file_path=(2928.18, False))
    assert var_21 is False
    var_22 = export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    assert var_22 is False
    var_23 = export_assets_.export_assets(file_name=var_20)
    assert var_23 is False


def test_24():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = set
    var_7 = export_assets_.export_assets(file_name=var_6)
    assert var_7 is False
    var_8 = bool
    var_9 = export_assets_.export_assets(file_name=744.52, replace=var_8)
    assert var_9 is False
    var_10 = bool
    var_11 = export_assets_.export_assets(file_name=744.52, replace=var_10)
    assert var_11 is False
    var_12 = object
    var_13 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_12
    )
    assert var_13 is False
    var_14 = lambda *args, **kwargs: False
    var_15 = export_assets_.export_assets(file_name=var_14, file_path=(2928.18, False))
    assert var_15 is False
    var_16 = object
    var_17 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_16
    )
    assert var_17 is False
    var_18 = export_assets_.export_assets(file_name=var_16)
    assert var_18 is False
    var_19 = bool
    var_20 = export_assets_.export_assets(file_name=744.52, replace=var_19)
    assert var_20 is False
    var_21 = export_assets_.export_assets(file_name=201.28)
    assert var_21 is False
    var_22 = export_assets_.export_assets(file_name=var_16)
    assert var_22 is False
    var_23 = object
    var_24 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_23
    )
    assert var_24 is False
    var_25 = bool
    var_26 = export_assets_.export_assets(file_name=744.52, replace=var_25)
    assert var_26 is False
    var_27 = object
    var_28 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_27
    )
    assert var_28 is False
    var_29 = lambda *args, **kwargs: False
    var_30 = export_assets_.export_assets(file_name=var_29, file_path=(2928.18, False))
    assert var_30 is False
    var_31 = export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    assert var_31 is False
    var_32 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_32 is False
    var_33 = object
    var_34 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_33
    )
    assert var_34 is False
    var_35 = object
    var_36 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_35
    )
    assert var_36 is False
    var_37 = export_assets_.export_assets(file_name=var_35)
    assert var_37 is False
    var_38 = bool
    var_39 = export_assets_.export_assets(file_name=744.52, replace=var_38)
    assert var_39 is False
    var_40 = export_assets_.export_assets(file_name=201.28)
    assert var_40 is False
    var_41 = object
    var_42 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_41
    )
    assert var_42 is False
    var_43 = export_assets_.export_assets(file_name=var_41)
    assert var_43 is False
    var_44 = export_assets_.export_assets(
        file_name=complex(-1688.439279, -1056.0), fields=var_3, file_path=var_15
    )
    assert var_44 is False


def test_25():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = object
    var_3 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    assert var_3 is False
    var_4 = export_assets_.export_assets(file_name=var_2)
    assert var_4 is False
    var_5 = bool
    var_6 = export_assets_.export_assets(file_name=744.52, replace=var_5)
    assert var_6 is False
    var_7 = export_assets_.export_assets(file_name=201.28)
    assert var_7 is False
    var_8 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_8 is False
    var_9 = object
    var_10 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    assert var_10 is False
    var_11 = export_assets_.export_assets(file_name=var_9)
    assert var_11 is False
    var_12 = bool
    var_13 = export_assets_.export_assets(file_name=744.52, replace=var_12)
    assert var_13 is False
    var_14 = export_assets_.export_assets(file_name=201.28)
    assert var_14 is False
    var_15 = set
    var_16 = export_assets_.export_assets(file_name=var_15)
    assert var_16 is False
    var_17 = object
    var_18 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_17
    )
    assert var_18 is False
    var_19 = export_assets_.export_assets(file_name=var_17)
    assert var_19 is False
    var_20 = bool
    var_21 = export_assets_.export_assets(file_name=744.52, replace=var_20)
    assert var_21 is False
    var_22 = export_assets_.export_assets(file_name=201.28)
    assert var_22 is False
    var_23 = export_assets_.export_assets(file_name=var_17)
    assert var_23 is False
    var_24 = object
    var_25 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_24
    )
    assert var_25 is False
    var_26 = bool
    var_27 = export_assets_.export_assets(file_name=744.52, replace=var_26)
    assert var_27 is False
    var_28 = object
    var_29 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_28
    )
    assert var_29 is False
    var_30 = lambda *args, **kwargs: False
    var_31 = export_assets_.export_assets(file_name=var_30, file_path=(2928.18, False))
    assert var_31 is False
    var_32 = export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    assert var_32 is False
    var_33 = object
    var_34 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_33
    )
    assert var_34 is False
    var_35 = export_assets_.export_assets(file_name=var_33)
    assert var_35 is False
    var_36 = bool
    var_37 = export_assets_.export_assets(file_name=744.52, replace=var_36)
    assert var_37 is False
    var_38 = bool
    var_39 = export_assets_.export_assets(file_name=744.52, replace=var_38)
    assert var_39 is False
    var_40 = object
    var_41 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_40
    )
    assert var_41 is False
    var_42 = lambda *args, **kwargs: False
    var_43 = export_assets_.export_assets(file_name=var_42, file_path=(2928.18, False))
    assert var_43 is False
    var_44 = export_assets_.export_assets(file_name=var_40, file_path=var_35)
    assert var_44 is False


@pytest.mark.xfail(strict=True)
def test_26():
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_27():
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_28():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = object
    var_3 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    assert var_3 is False
    var_4 = export_assets_.export_assets(file_name=var_2)
    assert var_4 is False
    var_5 = bool
    var_6 = export_assets_.export_assets(file_name=744.52, replace=var_5)
    assert var_6 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_29():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = object
    var_4 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_3
    )
    assert var_4 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_30():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = object
    var_7 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_6
    )
    assert var_7 is False
    var_8 = export_assets_.export_assets(file_name=var_6)
    assert var_8 is False
    var_9 = object
    var_10 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    assert var_10 is False
    var_11 = bool
    var_12 = export_assets_.export_assets(file_name=744.52, replace=var_11)
    assert var_12 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_31():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = bool
    var_7 = export_assets_.export_assets(file_name=744.52, replace=var_6)
    assert var_7 is False
    var_8 = object
    var_9 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    assert var_9 is False
    var_10 = export_assets_.export_assets(file_name=var_8)
    assert var_10 is False
    var_11 = bool
    var_12 = export_assets_.export_assets(file_name=744.52, replace=var_11)
    assert var_12 is False
    var_13 = export_assets_.export_assets(file_name=201.28)
    assert var_13 is False
    var_14 = export_assets_.export_assets(file_name=var_8)
    assert var_14 is False
    export_assets_.export_assets_menu(
        file_path=b"\xee\x01\xff\xf7*\xd3\x17\x88{\xed\xca"
    )


def test_32():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = object
    var_6 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_5
    )
    assert var_6 is False
    var_7 = lambda *args, **kwargs: False
    var_8 = export_assets_.export_assets(file_name=var_7, file_path=(2928.18, False))
    assert var_8 is False
    var_9 = object
    var_10 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    assert var_10 is False
    var_11 = export_assets_.export_assets(file_name=var_9)
    assert var_11 is False
    var_12 = bool
    var_13 = export_assets_.export_assets(file_name=744.52, replace=var_12)
    assert var_13 is False
    var_14 = export_assets_.export_assets(file_name=201.28)
    assert var_14 is False
    var_15 = export_assets_.export_assets(file_name=var_9)
    assert var_15 is False
    var_16 = bool
    var_17 = export_assets_.export_assets(file_name=744.52, replace=var_16)
    assert var_17 is False
    var_18 = object
    var_19 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_18
    )
    assert var_19 is False
    var_20 = export_assets_.export_assets(file_name=var_18)
    assert var_20 is False
    var_21 = bool
    var_22 = export_assets_.export_assets(file_name=744.52, replace=var_21)
    assert var_22 is False
    var_23 = export_assets_.export_assets(file_name=201.28)
    assert var_23 is False
    var_24 = object
    var_25 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_24
    )
    assert var_25 is False
    var_26 = export_assets_.export_assets(file_name=1660.33)
    assert var_26 is False


@pytest.mark.xfail(strict=True)
def test_33():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = export_assets_.export_assets(file_name=var_0)
    assert var_6 is False
    var_7 = object
    var_8 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_7
    )
    assert var_8 is False
    var_9 = export_assets_.export_assets(file_name=var_7)
    assert var_9 is False
    var_10 = object
    var_11 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_10
    )
    assert var_11 is False
    var_12 = bool
    var_13 = export_assets_.export_assets(file_name=744.52, replace=var_12)
    assert var_13 is False
    var_14 = object
    var_15 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_14
    )
    assert var_15 is False
    var_16 = lambda *args, **kwargs: False
    var_17 = export_assets_.export_assets(file_name=var_16, file_path=(2928.18, False))
    assert var_17 is False
    var_18 = object
    var_19 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_18
    )
    assert var_19 is False
    var_20 = export_assets_.export_assets(file_name=var_18)
    assert var_20 is False
    var_21 = bool
    var_22 = export_assets_.export_assets(file_name=744.52, replace=var_21)
    assert var_22 is False
    var_23 = export_assets_.export_assets(file_name=201.28)
    assert var_23 is False
    var_24 = bool
    var_25 = export_assets_.export_assets(file_name=744.52, replace=var_24)
    assert var_25 is False
    export_assets_.export_assets_menu(file_path=None)


@pytest.mark.xfail(strict=True)
def test_34():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = export_assets_.export_assets(file_name=var_0)
    assert var_6 is False
    export_assets_.export_assets_menu(file_path=var_3)


def test_35():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = object
    var_7 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_6
    )
    assert var_7 is False
    var_8 = export_assets_.export_assets(file_name=var_6)
    assert var_8 is False
    var_9 = bool
    var_10 = export_assets_.export_assets(file_name=744.52, replace=var_9)
    assert var_10 is False
    var_11 = export_assets_.export_assets(file_name=201.28)
    assert var_11 is False
    var_12 = set
    var_13 = export_assets_.export_assets(file_name=var_12)
    assert var_13 is False
    var_14 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_14 is False
    var_15 = object
    var_16 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_15
    )
    assert var_16 is False
    var_17 = export_assets_.export_assets(file_name=var_15)
    assert var_17 is False
    var_18 = bool
    var_19 = export_assets_.export_assets(file_name=744.52, replace=var_18)
    assert var_19 is False
    var_20 = export_assets_.export_assets(file_name=201.28)
    assert var_20 is False
    var_21 = export_assets_.export_assets(file_name=var_15)
    assert var_21 is False
    var_22 = export_assets_.export_assets(file_name=False, fields=set(), replace=True)
    assert var_22 is False


@pytest.mark.xfail(strict=True)
def test_36():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = bool
    var_3 = export_assets_.export_assets(file_name=744.52, replace=var_2)
    assert var_3 is False
    var_4 = bool
    var_5 = export_assets_.export_assets(file_name=744.52, replace=var_4)
    assert var_5 is False
    var_6 = object
    var_7 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_6
    )
    assert var_7 is False
    var_8 = lambda *args, **kwargs: False
    var_9 = export_assets_.export_assets(file_name=var_8, file_path=(2928.18, False))
    assert var_9 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_37():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = object
    var_4 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_3
    )
    assert var_4 is False
    var_5 = object
    var_6 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_5
    )
    assert var_6 is False
    var_7 = export_assets_.export_assets(file_name=var_5)
    assert var_7 is False
    var_8 = bool
    var_9 = export_assets_.export_assets(file_name=744.52, replace=var_8)
    assert var_9 is False
    var_10 = export_assets_.export_assets(file_name=201.28)
    assert var_10 is False
    var_11 = set
    var_12 = export_assets_.export_assets(file_name=var_11)
    assert var_12 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_38():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = export_assets_.export_assets(file_name=var_0)
    assert var_6 is False
    var_7 = object
    var_8 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_7
    )
    assert var_8 is False
    var_9 = export_assets_.export_assets(file_name=var_7)
    assert var_9 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_39():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_40():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = bool
    var_7 = export_assets_.export_assets(file_name=744.52, replace=var_6)
    assert var_7 is False
    var_8 = object
    var_9 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    assert var_9 is False
    var_10 = lambda *args, **kwargs: False
    var_11 = export_assets_.export_assets(file_name=var_10, file_path=(2928.18, False))
    assert var_11 is False
    var_12 = object
    var_13 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_12
    )
    assert var_13 is False
    var_14 = export_assets_.export_assets(file_name=var_12)
    assert var_14 is False
    var_15 = bool
    var_16 = export_assets_.export_assets(file_name=744.52, replace=var_15)
    assert var_16 is False
    var_17 = export_assets_.export_assets(file_name=201.28)
    assert var_17 is False
    var_18 = set
    var_19 = export_assets_.export_assets(file_name=var_18)
    assert var_19 is False
    var_20 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_20 is False
    var_21 = bool
    var_22 = export_assets_.export_assets(file_name=744.52, replace=var_21)
    assert var_22 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_41():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = bool
    var_3 = export_assets_.export_assets(file_name=744.52, replace=var_2)
    assert var_3 is False
    var_4 = object
    var_5 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    assert var_5 is False
    var_6 = lambda *args, **kwargs: False
    var_7 = export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    assert var_7 is False
    var_8 = export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    assert var_8 is False
    var_9 = object
    var_10 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    assert var_10 is False
    var_11 = export_assets_.export_assets(file_name=var_9)
    assert var_11 is False
    var_12 = bool
    var_13 = export_assets_.export_assets(file_name=744.52, replace=var_12)
    assert var_13 is False
    var_14 = export_assets_.export_assets(file_name=201.28)
    assert var_14 is False
    var_15 = export_assets_.export_assets(file_name=var_9)
    assert var_15 is False
    var_16 = object
    var_17 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_16
    )
    assert var_17 is False
    var_18 = export_assets_.export_assets(file_name=var_16)
    assert var_18 is False
    var_19 = bool
    var_20 = export_assets_.export_assets(file_name=744.52, replace=var_19)
    assert var_20 is False
    var_21 = export_assets_.export_assets(file_name=201.28)
    assert var_21 is False
    var_22 = set
    var_23 = export_assets_.export_assets(file_name=var_22)
    assert var_23 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_42():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = bool
    var_3 = export_assets_.export_assets(file_name=744.52, replace=var_2)
    assert var_3 is False
    var_4 = object
    var_5 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    assert var_5 is False
    var_6 = lambda *args, **kwargs: False
    var_7 = export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    assert var_7 is False
    var_8 = export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    assert var_8 is False
    var_9 = object
    var_10 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    assert var_10 is False
    var_11 = export_assets_.export_assets(file_name=var_9)
    assert var_11 is False
    var_12 = bool
    var_13 = export_assets_.export_assets(file_name=744.52, replace=var_12)
    assert var_13 is False
    var_14 = export_assets_.export_assets(file_name=201.28)
    assert var_14 is False
    var_15 = export_assets_.export_assets(file_name=var_9)
    assert var_15 is False
    var_16 = object
    var_17 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_16
    )
    assert var_17 is False
    var_18 = export_assets_.export_assets(file_name=var_16)
    assert var_18 is False
    var_19 = bool
    var_20 = export_assets_.export_assets(file_name=744.52, replace=var_19)
    assert var_20 is False
    var_21 = export_assets_.export_assets(file_name=201.28)
    assert var_21 is False
    var_22 = set
    var_23 = export_assets_.export_assets(file_name=var_22)
    assert var_23 is False
    var_24 = object
    var_25 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_24
    )
    assert var_25 is False
    var_26 = export_assets_.export_assets(file_name=var_24)
    assert var_26 is False
    var_27 = bool
    var_28 = export_assets_.export_assets(file_name=744.52, replace=var_27)
    assert var_28 is False
    var_29 = export_assets_.export_assets(file_name=201.28)
    assert var_29 is False
    var_30 = bool
    var_31 = export_assets_.export_assets(file_name=744.52, replace=var_30)
    assert var_31 is False
    var_32 = object
    var_33 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_32
    )
    assert var_33 is False
    var_34 = lambda *args, **kwargs: False
    var_35 = export_assets_.export_assets(file_name=var_34, file_path=(2928.18, False))
    assert var_35 is False
    var_36 = bool
    var_37 = export_assets_.export_assets(file_name=744.52, replace=var_36)
    assert var_37 is False
    var_38 = object
    var_39 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_38
    )
    assert var_39 is False
    var_40 = export_assets_.export_assets(file_name=var_38)
    assert var_40 is False
    var_41 = object
    var_42 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_41
    )
    assert var_42 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_43():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = bool
    var_3 = export_assets_.export_assets(file_name=744.52, replace=var_2)
    assert var_3 is False
    var_4 = object
    var_5 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    assert var_5 is False
    var_6 = lambda *args, **kwargs: False
    var_7 = export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    assert var_7 is False
    var_8 = object
    var_9 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    assert var_9 is False
    var_10 = export_assets_.export_assets(file_name=var_8)
    assert var_10 is False
    var_11 = bool
    var_12 = export_assets_.export_assets(file_name=744.52, replace=var_11)
    assert var_12 is False
    var_13 = export_assets_.export_assets(file_name=201.28)
    assert var_13 is False
    var_14 = export_assets_.export_assets(file_name=var_8)
    assert var_14 is False
    var_15 = object
    var_16 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_15
    )
    assert var_16 is False
    var_17 = export_assets_.export_assets(file_name=var_15)
    assert var_17 is False
    export_assets_.export_assets_menu(file_path=var_2)


@pytest.mark.xfail(strict=True)
def test_44():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = bool
    var_3 = export_assets_.export_assets(file_name=744.52, replace=var_2)
    assert var_3 is False
    var_4 = object
    var_5 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    assert var_5 is False
    var_6 = lambda *args, **kwargs: False
    var_7 = export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    assert var_7 is False
    var_8 = export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    assert var_8 is False
    var_9 = object
    var_10 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    assert var_10 is False
    var_11 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_11 is False
    var_12 = object
    var_13 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_12
    )
    assert var_13 is False
    var_14 = export_assets_.export_assets(file_name=var_12)
    assert var_14 is False
    var_15 = bool
    var_16 = export_assets_.export_assets(file_name=744.52, replace=var_15)
    assert var_16 is False
    var_17 = export_assets_.export_assets(file_name=201.28)
    assert var_17 is False
    var_18 = bool
    var_19 = export_assets_.export_assets(file_name=744.52, replace=var_18)
    assert var_19 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_45():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = set
    var_7 = export_assets_.export_assets(file_name=var_6)
    assert var_7 is False
    var_8 = object
    var_9 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    assert var_9 is False
    var_10 = export_assets_.export_assets(file_name=var_8)
    assert var_10 is False
    var_11 = bool
    var_12 = export_assets_.export_assets(file_name=744.52, replace=var_11)
    assert var_12 is False
    var_13 = export_assets_.export_assets(file_name=201.28)
    assert var_13 is False
    export_assets_.export_assets_menu(file_path=var_13)


@pytest.mark.xfail(strict=True)
def test_46():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = set
    var_7 = export_assets_.export_assets(file_name=var_6)
    assert var_7 is False
    var_8 = bool
    var_9 = export_assets_.export_assets(file_name=744.52, replace=var_8)
    assert var_9 is False
    var_10 = object
    var_11 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_10
    )
    assert var_11 is False
    var_12 = lambda *args, **kwargs: False
    var_13 = export_assets_.export_assets(file_name=var_12, file_path=(2928.18, False))
    assert var_13 is False
    var_14 = bool
    var_15 = export_assets_.export_assets(file_name=744.52, replace=var_14)
    assert var_15 is False
    var_16 = object
    var_17 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_16
    )
    assert var_17 is False
    var_18 = bool
    var_19 = export_assets_.export_assets(file_name=744.52, replace=var_18)
    assert var_19 is False
    var_20 = object
    var_21 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_20
    )
    assert var_21 is False
    var_22 = lambda *args, **kwargs: False
    var_23 = export_assets_.export_assets(file_name=var_22, file_path=(2928.18, False))
    assert var_23 is False
    var_24 = export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    assert var_24 is False
    var_25 = object
    var_26 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_25
    )
    assert var_26 is False
    var_27 = export_assets_.export_assets(file_name=var_25)
    assert var_27 is False
    var_28 = bool
    var_29 = export_assets_.export_assets(file_name=744.52, replace=var_28)
    assert var_29 is False
    var_30 = export_assets_.export_assets(file_name=201.28)
    assert var_30 is False
    var_31 = object
    var_32 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_31
    )
    assert var_32 is False
    var_33 = export_assets_.export_assets(file_name=var_31)
    assert var_33 is False
    var_34 = bool
    var_35 = export_assets_.export_assets(file_name=744.52, replace=var_34)
    assert var_35 is False
    var_36 = export_assets_.export_assets(file_name=201.28)
    assert var_36 is False
    var_37 = export_assets_.export_assets(file_name=var_31)
    assert var_37 is False
    var_38 = object
    var_39 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_38
    )
    assert var_39 is False
    var_40 = export_assets_.export_assets(file_name=var_38)
    assert var_40 is False
    var_41 = object
    var_42 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_41
    )
    assert var_42 is False
    var_43 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_43 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_47():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    export_assets_.export_assets_menu(file_path=var_3)


@pytest.mark.xfail(strict=True)
def test_48():
    var_0 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_0 is False
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = object
    var_2 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_1
    )
    assert var_2 is False
    var_3 = export_assets_.export_assets(file_name=var_1)
    assert var_3 is False
    var_4 = bool
    var_5 = export_assets_.export_assets(file_name=744.52, replace=var_4)
    assert var_5 is False
    var_6 = export_assets_.export_assets(file_name=201.28)
    assert var_6 is False
    var_7 = export_assets_.export_assets(file_name=var_1)
    assert var_7 is False
    var_8 = object
    var_9 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    assert var_9 is False
    var_10 = export_assets_.export_assets(file_name=var_8)
    assert var_10 is False
    var_11 = object
    var_12 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_11
    )
    assert var_12 is False
    var_13 = export_assets_.export_assets(file_name=var_11)
    assert var_13 is False
    var_14 = bool
    var_15 = export_assets_.export_assets(file_name=744.52, replace=var_14)
    assert var_15 is False
    var_16 = export_assets_.export_assets(file_name=201.28)
    assert var_16 is False
    var_17 = set
    var_18 = export_assets_.export_assets(file_name=var_17)
    assert var_18 is False
    var_19 = object
    var_20 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_19
    )
    assert var_20 is False
    var_21 = export_assets_.export_assets(file_name=var_19)
    assert var_21 is False
    var_22 = bool
    var_23 = export_assets_.export_assets(file_name=744.52, replace=var_22)
    assert var_23 is False
    var_24 = export_assets_.export_assets(file_name=201.28)
    assert var_24 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_49():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = object
    var_3 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    assert var_3 is False
    var_4 = export_assets_.export_assets(file_name=var_2)
    assert var_4 is False
    var_5 = bool
    var_6 = export_assets_.export_assets(file_name=744.52, replace=var_5)
    assert var_6 is False
    var_7 = export_assets_.export_assets(file_name=201.28)
    assert var_7 is False
    var_8 = export_assets_.export_assets(file_name=var_2)
    assert var_8 is False
    var_9 = bool
    var_10 = export_assets_.export_assets(file_name=744.52, replace=var_9)
    assert var_10 is False
    var_11 = object
    var_12 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_11
    )
    assert var_12 is False
    var_13 = export_assets_.export_assets(file_name=var_11)
    assert var_13 is False
    var_14 = bool
    var_15 = export_assets_.export_assets(file_name=744.52, replace=var_14)
    assert var_15 is False
    var_16 = export_assets_.export_assets(file_name=201.28)
    assert var_16 is False
    var_17 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_17 is False
    var_18 = object
    var_19 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_18
    )
    assert var_19 is False
    var_20 = export_assets_.export_assets(file_name=var_18)
    assert var_20 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_50():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = object
    var_4 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_3
    )
    assert var_4 is False
    var_5 = object
    var_6 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_5
    )
    assert var_6 is False
    var_7 = export_assets_.export_assets(file_name=var_5)
    assert var_7 is False
    var_8 = bool
    var_9 = export_assets_.export_assets(file_name=744.52, replace=var_8)
    assert var_9 is False
    var_10 = export_assets_.export_assets(file_name=201.28)
    assert var_10 is False
    var_11 = object
    var_12 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_11
    )
    assert var_12 is False
    var_13 = export_assets_.export_assets(file_name=var_11)
    assert var_13 is False
    var_14 = bool
    var_15 = export_assets_.export_assets(file_name=744.52, replace=var_14)
    assert var_15 is False
    var_16 = export_assets_.export_assets(file_name=201.28)
    assert var_16 is False
    var_17 = export_assets_.export_assets(file_name=var_11)
    assert var_17 is False
    var_18 = bool
    var_19 = export_assets_.export_assets(file_name=744.52, replace=var_18)
    assert var_19 is False
    var_20 = object
    var_21 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_20
    )
    assert var_21 is False
    var_22 = lambda *args, **kwargs: False
    var_23 = export_assets_.export_assets(file_name=var_22, file_path=(2928.18, False))
    assert var_23 is False
    var_24 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_24 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_51():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = object
    var_7 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_6
    )
    assert var_7 is False
    var_8 = object
    var_9 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    assert var_9 is False
    var_10 = bool
    var_11 = export_assets_.export_assets(file_name=744.52, replace=var_10)
    assert var_11 is False
    var_12 = object
    var_13 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_12
    )
    assert var_13 is False
    var_14 = lambda *args, **kwargs: False
    var_15 = export_assets_.export_assets(file_name=var_14, file_path=(2928.18, False))
    assert var_15 is False
    var_16 = export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    assert var_16 is False
    var_17 = bool
    var_18 = export_assets_.export_assets(file_name=744.52, replace=var_17)
    assert var_18 is False
    var_19 = object
    var_20 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_19
    )
    assert var_20 is False
    var_21 = lambda *args, **kwargs: False
    var_22 = export_assets_.export_assets(file_name=var_21, file_path=(2928.18, False))
    assert var_22 is False
    var_23 = bool
    var_24 = export_assets_.export_assets(file_name=744.52, replace=var_23)
    assert var_24 is False
    var_25 = object
    var_26 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_25
    )
    assert var_26 is False
    var_27 = export_assets_.export_assets(file_name=var_25)
    assert var_27 is False
    var_28 = bool
    var_29 = export_assets_.export_assets(file_name=744.52, replace=var_28)
    assert var_29 is False
    var_30 = export_assets_.export_assets(file_name=201.28)
    assert var_30 is False
    var_31 = export_assets_.export_assets(file_name=var_25)
    assert var_31 is False
    var_32 = object
    var_33 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_32
    )
    assert var_33 is False
    var_34 = export_assets_.export_assets(file_name=var_32)
    assert var_34 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = bool
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(file_name=744.52, replace=var_0)
    assert var_1 is False
    var_2 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_2 is False
    var_3 = object
    var_4 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_3
    )
    assert var_4 is False
    var_5 = object
    var_6 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_5
    )
    assert var_6 is False
    var_7 = export_assets_.export_assets(file_name=var_5)
    assert var_7 is False
    var_8 = bool
    var_9 = export_assets_.export_assets(file_name=744.52, replace=var_8)
    assert var_9 is False
    var_10 = export_assets_.export_assets(file_name=201.28)
    assert var_10 is False
    var_11 = bool
    var_12 = export_assets_.export_assets(file_name=744.52, replace=var_11)
    assert var_12 is False
    var_13 = object
    var_14 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_13
    )
    assert var_14 is False
    var_15 = lambda *args, **kwargs: False
    var_16 = export_assets_.export_assets(file_name=var_15, file_path=(2928.18, False))
    assert var_16 is False
    var_17 = object
    var_18 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_17
    )
    assert var_18 is False
    var_19 = export_assets_.export_assets(file_name=var_17)
    assert var_19 is False
    var_20 = bool
    var_21 = export_assets_.export_assets(file_name=744.52, replace=var_20)
    assert var_21 is False
    var_22 = export_assets_.export_assets(file_name=201.28)
    assert var_22 is False
    var_23 = set
    var_24 = export_assets_.export_assets(file_name=var_23)
    assert var_24 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_53():
    var_0 = bool
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(file_name=744.52, replace=var_0)
    assert var_1 is False
    var_2 = object
    var_3 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    assert var_3 is False
    var_4 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_4 is False
    var_5 = object
    var_6 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_5
    )
    assert var_6 is False
    var_7 = bool
    var_8 = export_assets_.export_assets(file_name=744.52, replace=var_7)
    assert var_8 is False
    var_9 = object
    var_10 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    assert var_10 is False
    var_11 = lambda *args, **kwargs: False
    var_12 = export_assets_.export_assets(file_name=var_11, file_path=(2928.18, False))
    assert var_12 is False
    var_13 = export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    assert var_13 is False
    var_14 = object
    var_15 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_14
    )
    assert var_15 is False
    var_16 = export_assets_.export_assets(file_name=var_14)
    assert var_16 is False
    var_17 = object
    var_18 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_17
    )
    assert var_18 is False
    var_19 = export_assets_.export_assets(file_name=var_17)
    assert var_19 is False
    var_20 = bool
    var_21 = export_assets_.export_assets(file_name=744.52, replace=var_20)
    assert var_21 is False
    var_22 = export_assets_.export_assets(file_name=201.28)
    assert var_22 is False
    var_23 = set
    var_24 = export_assets_.export_assets(file_name=var_23)
    assert var_24 is False
    var_25 = object
    var_26 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_25
    )
    assert var_26 is False
    var_27 = export_assets_.export_assets(file_name=var_25)
    assert var_27 is False
    var_28 = bool
    var_29 = export_assets_.export_assets(file_name=744.52, replace=var_28)
    assert var_29 is False
    var_30 = export_assets_.export_assets(file_name=201.28)
    assert var_30 is False
    var_31 = export_assets_.export_assets(file_name=var_25)
    assert var_31 is False
    var_32 = bool
    var_33 = export_assets_.export_assets(file_name=744.52, replace=var_32)
    assert var_33 is False
    var_34 = object
    var_35 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_34
    )
    assert var_35 is False
    var_36 = lambda *args, **kwargs: False
    var_37 = export_assets_.export_assets(file_name=var_36, file_path=(2928.18, False))
    assert var_37 is False
    export_assets_.export_assets_menu(file_path=var_5)


@pytest.mark.xfail(strict=True)
def test_54():
    var_0 = bool
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(file_name=744.52, replace=var_0)
    assert var_1 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_55():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = object
    var_4 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_3
    )
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=var_3)
    assert var_5 is False
    var_6 = bool
    var_7 = export_assets_.export_assets(file_name=744.52, replace=var_6)
    assert var_7 is False
    var_8 = export_assets_.export_assets(file_name=201.28)
    assert var_8 is False
    var_9 = object
    var_10 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    assert var_10 is False
    var_11 = bool
    var_12 = export_assets_.export_assets(file_name=744.52, replace=var_11)
    assert var_12 is False
    export_assets_.export_assets_menu()


@pytest.mark.xfail(strict=True)
def test_56():
    var_0 = object
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
    var_1 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_0
    )
    assert var_1 is False
    var_2 = export_assets_.export_assets(file_name=var_0)
    assert var_2 is False
    var_3 = bool
    var_4 = export_assets_.export_assets(file_name=744.52, replace=var_3)
    assert var_4 is False
    var_5 = export_assets_.export_assets(file_name=201.28)
    assert var_5 is False
    var_6 = set
    var_7 = export_assets_.export_assets(file_name=var_6)
    assert var_7 is False
    var_8 = export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    assert var_8 is False
    var_9 = bool
    var_10 = export_assets_.export_assets(file_name=744.52, replace=var_9)
    assert var_10 is False
    var_11 = object
    var_12 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_11
    )
    assert var_12 is False
    var_13 = lambda *args, **kwargs: False
    var_14 = export_assets_.export_assets(file_name=var_13, file_path=(2928.18, False))
    assert var_14 is False
    var_15 = object
    var_16 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_15
    )
    assert var_16 is False
    var_17 = object
    var_18 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_17
    )
    assert var_18 is False
    var_19 = export_assets_.export_assets(file_name=var_17)
    assert var_19 is False
    var_20 = bool
    var_21 = export_assets_.export_assets(file_name=744.52, replace=var_20)
    assert var_21 is False
    var_22 = export_assets_.export_assets(file_name=201.28)
    assert var_22 is False
    var_23 = export_assets_.export_assets(file_name=var_17)
    assert var_23 is False
    var_24 = object
    var_25 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_24
    )
    assert var_25 is False
    var_26 = export_assets_.export_assets(file_name=var_24)
    assert var_26 is False
    var_27 = bool
    var_28 = export_assets_.export_assets(file_name=744.52, replace=var_27)
    assert var_28 is False
    var_29 = export_assets_.export_assets(file_name=201.28)
    assert var_29 is False
    var_30 = object
    var_31 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_30
    )
    assert var_31 is False
    var_32 = export_assets_.export_assets(file_name=var_30)
    assert var_32 is False
    export_assets_.export_assets_menu()


def test_57():
    var_0 = export_assets_.export_assets(file_name=False, file_path=(-2429, 0))
    assert var_0 is False
    assert export_assets_.EXPORT_FIELDS == (
        "asset_id",
        "name",
        "category",
        "value",
        "status",
        "location",
    )
    assert export_assets_.INVALID_CHARACTERS == '<>:"/\\|?*'
