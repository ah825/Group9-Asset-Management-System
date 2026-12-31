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
    export_assets_.export_assets(file_name=var_0)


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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)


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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_0)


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
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    var_4 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_4, file_path=(2928.18, False))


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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_0)
    var_7 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_7)
    var_9 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    var_11 = lambda *args, **kwargs: False
    var_12 = export_assets_.export_assets(file_name=var_11, file_path=(2928.18, False))
    var_13 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_13
    )
    export_assets_.export_assets(file_name=var_13)
    var_16 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_16)
    export_assets_.export_assets(file_name=201.28)
    var_19 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_19
    )
    export_assets_.export_assets(file_name=var_1, fields=var_12, file_path=var_9)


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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    var_6 = set
    export_assets_.export_assets(file_name=var_6)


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
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    export_assets_.export_assets(file_name=var_2)
    var_5 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_5)
    export_assets_.export_assets(file_name=201.28)
    var_8 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_8)
    var_10 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_10
    )
    var_12 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_12, file_path=(2928.18, False))
    var_14 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_14
    )
    export_assets_.export_assets(file_name=var_14)
    var_17 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_17
    )
    export_assets_.export_assets(file_name=var_17)
    var_20 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_20)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_17)
    var_24 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_24
    )
    export_assets_.export_assets(file_name=var_24)
    var_27 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_27)
    export_assets_.export_assets(file_name=201.28)
    var_30 = set
    export_assets_.export_assets(file_name=var_30)
    export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    export_assets_.export_assets(file_name=complex(-410.1727, 321.2), fields=True)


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
    var_3 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_3
    )
    var_5 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_5, file_path=(2928.18, False))
    var_7 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_7)
    var_9 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    export_assets_.export_assets(file_name=var_9)
    var_12 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_12)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_2)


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
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    var_6 = set
    export_assets_.export_assets(file_name=var_6)
    export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    var_9 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_9)
    export_assets_.export_assets(file_name=var_9, replace=var_2)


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
    export_assets_.export_assets(file_name=744.52, replace=var_2)
    var_4 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    var_6 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    var_8 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    export_assets_.export_assets(file_name=var_8)
    var_11 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_11)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_8)
    export_assets_.export_assets(
        file_name={
            "category": "8en.;BYvcCm%",
            "That file already exists, replace it? (y/n): ": -2664,
            "r": 835,
        }
    )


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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    var_6 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_6)
    var_8 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    var_10 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_10, file_path=(2928.18, False))
    var_12 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_12
    )
    export_assets_.export_assets(file_name=var_12)
    var_15 = object
    var_16 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_15
    )
    export_assets_.export_assets(file_name=var_15)
    var_18 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_18)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_15)
    export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    var_23 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_23)
    var_25 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_25
    )
    export_assets_.export_assets(file_name=var_25)
    var_28 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_28)
    export_assets_.export_assets(file_name=201.28)
    var_31 = set
    export_assets_.export_assets(file_name=var_31)
    export_assets_.export_assets(file_name=var_16, file_path=var_0)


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
    export_assets_.export_assets(file_name=744.52, replace=var_2)
    var_4 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    export_assets_.export_assets(file_name=var_4)
    var_7 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_7)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_4)
    export_assets_.export_assets(file_name=var_7)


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
    export_assets_.export_assets(file_name=744.52, replace=var_2)
    var_4 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    var_6 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )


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
    export_assets_.export_assets(file_name=744.52, replace=var_2)
    var_4 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    var_6 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    var_9 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_9)
    var_11 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_11
    )
    var_13 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_13, file_path=(2928.18, False))
    export_assets_.export_assets(file_name=-1180)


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
    export_assets_.export_assets(file_name=744.52, replace=var_2)
    var_4 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    var_6 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    var_9 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    export_assets_.export_assets(file_name=var_9)
    var_12 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_12)
    export_assets_.export_assets(file_name=201.28)
    var_15 = set
    export_assets_.export_assets(file_name=var_15)
    var_17 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_17
    )
    export_assets_.export_assets(file_name=var_17)
    var_20 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_20)
    var_22 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_22
    )
    var_24 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_24, file_path=(2928.18, False))
    var_26 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_26
    )
    export_assets_.export_assets(file_name=var_26)
    var_29 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_29)
    export_assets_.export_assets(file_name=201.28)
    var_32 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_32
    )
    var_34 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_34
    )
    export_assets_.export_assets(file_name=var_34)
    var_37 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_37)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_34)
    export_assets_.export_assets(file_name={"y": 4})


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
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    var_4 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    export_assets_.export_assets(file_name=var_4)
    var_7 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_7)
    export_assets_.export_assets(file_name=201.28)
    var_10 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_10
    )
    export_assets_.export_assets(file_name=var_10)
    var_13 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_13)
    export_assets_.export_assets(file_name=201.28)
    var_16 = set
    export_assets_.export_assets(file_name=var_16)
    var_18 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_18
    )
    export_assets_.export_assets(file_name=var_18)
    var_21 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_21
    )
    var_23 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_23)
    var_25 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_25
    )
    var_27 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_27, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    var_31 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_31)
    var_33 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_33
    )
    var_35 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_35, file_path=(2928.18, False))
    var_37 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_37
    )
    export_assets_.export_assets(file_name=var_37)
    var_40 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_40)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_37)
    export_assets_.export_assets(file_name=var_37)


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
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_1
    )
    export_assets_.export_assets(file_name=var_1)
    var_4 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_4)
    export_assets_.export_assets(file_name=201.28)
    var_7 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_7)
    var_9 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    var_11 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_11, file_path=(2928.18, False))
    var_13 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_13
    )
    var_15 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_15
    )
    export_assets_.export_assets(file_name=var_15)
    var_18 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_18)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_15)
    var_22 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_22
    )
    export_assets_.export_assets(file_name=var_22)
    var_25 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_25)
    export_assets_.export_assets(file_name=201.28)
    var_28 = set
    export_assets_.export_assets(file_name=var_28)
    var_30 = object
    var_31 = export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_30
    )
    var_32 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_32)
    var_34 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_34
    )
    var_36 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_36, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    var_39 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_39
    )
    export_assets_.export_assets(file_name=var_39)
    export_assets_.export_assets(file_name=var_31)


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
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    var_4 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_4)
    var_6 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_6
    )
    var_8 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_8, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    var_11 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_11
    )
    export_assets_.export_assets(file_name=var_11)
    var_14 = bool
    var_15 = export_assets_.export_assets(file_name=744.52, replace=var_14)
    export_assets_.export_assets(file_name=201.28)
    var_17 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_17)
    var_19 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_19
    )
    export_assets_.export_assets(file_name=var_19)
    var_22 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_22
    )
    export_assets_.export_assets(file_name=var_22)
    var_25 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_25)
    export_assets_.export_assets(file_name=201.28)
    var_28 = set
    export_assets_.export_assets(file_name=var_28)
    var_30 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_30
    )
    export_assets_.export_assets(file_name=var_30)
    var_33 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_33)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_30)
    export_assets_.export_assets(file_name=var_15, file_path=var_33)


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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    var_6 = set
    export_assets_.export_assets(file_name=var_6)
    var_8 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    var_10 = export_assets_.export_assets(file_name=var_8)
    var_11 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_11)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_8)
    var_15 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_15
    )
    export_assets_.export_assets(file_name=var_15)
    var_18 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_18)
    export_assets_.export_assets(file_name=var_10)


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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    var_6 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_6)
    var_8 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    var_10 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_10, file_path=(2928.18, False))
    var_12 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_12
    )
    export_assets_.export_assets(file_name=var_12)
    var_15 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_15)
    var_17 = export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_12)
    var_19 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_19
    )
    export_assets_.export_assets(
        file_name=b"\xadU\xaa\x0c\x16\x9d\x98<\xb6Z4", replace=var_17, file_path=var_12
    )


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
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    var_4 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    export_assets_.export_assets(file_name=var_4)
    var_7 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_7)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_4)
    var_11 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_11
    )
    export_assets_.export_assets(file_name=var_11)
    var_14 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_14
    )
    var_16 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_16)
    var_18 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_18
    )
    var_20 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_20, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    export_assets_.export_assets(file_name=var_20)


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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    var_6 = set
    export_assets_.export_assets(file_name=var_6)
    var_8 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_8)
    var_10 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_10)
    var_12 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_12
    )
    var_14 = lambda *args, **kwargs: False
    var_15 = export_assets_.export_assets(file_name=var_14, file_path=(2928.18, False))
    var_16 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_16
    )
    export_assets_.export_assets(file_name=var_16)
    var_19 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_19)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_16)
    var_23 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_23
    )
    var_25 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_25)
    var_27 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_27
    )
    var_29 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_29, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    var_33 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_33
    )
    var_35 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_35
    )
    export_assets_.export_assets(file_name=var_35)
    var_38 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_38)
    export_assets_.export_assets(file_name=201.28)
    var_41 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_41
    )
    export_assets_.export_assets(file_name=var_41)
    export_assets_.export_assets(
        file_name=complex(-1688.439279, -1056.0), fields=var_3, file_path=var_15
    )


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
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    export_assets_.export_assets(file_name=var_2)
    var_5 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_5)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    var_9 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    export_assets_.export_assets(file_name=var_9)
    var_12 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_12)
    export_assets_.export_assets(file_name=201.28)
    var_15 = set
    export_assets_.export_assets(file_name=var_15)
    var_17 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_17
    )
    export_assets_.export_assets(file_name=var_17)
    var_20 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_20)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_17)
    var_24 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_24
    )
    var_26 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_26)
    var_28 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_28
    )
    var_30 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_30, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    var_33 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_33
    )
    var_35 = export_assets_.export_assets(file_name=var_33)
    var_36 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_36)
    var_38 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_38)
    var_40 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_40
    )
    var_42 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_42, file_path=(2928.18, False))
    export_assets_.export_assets(file_name=var_40, file_path=var_35)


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
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    export_assets_.export_assets(file_name=var_2)
    var_5 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_5)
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_3
    )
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    var_6 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_6
    )
    export_assets_.export_assets(file_name=var_6)
    var_9 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    var_11 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_11)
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    var_6 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_6)
    var_8 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    export_assets_.export_assets(file_name=var_8)
    var_11 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_11)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_8)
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    var_5 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_5
    )
    var_7 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_7, file_path=(2928.18, False))
    var_9 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    export_assets_.export_assets(file_name=var_9)
    var_12 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_12)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_9)
    var_16 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_16)
    var_18 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_18
    )
    export_assets_.export_assets(file_name=var_18)
    var_21 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_21)
    export_assets_.export_assets(file_name=201.28)
    var_24 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_24
    )
    export_assets_.export_assets(file_name=1660.33)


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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_0)
    var_7 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_7
    )
    export_assets_.export_assets(file_name=var_7)
    var_10 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_10
    )
    var_12 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_12)
    var_14 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_14
    )
    var_16 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_16, file_path=(2928.18, False))
    var_18 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_18
    )
    export_assets_.export_assets(file_name=var_18)
    var_21 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_21)
    export_assets_.export_assets(file_name=201.28)
    var_24 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_24)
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_0)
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    var_6 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_6
    )
    export_assets_.export_assets(file_name=var_6)
    var_9 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_9)
    export_assets_.export_assets(file_name=201.28)
    var_12 = set
    export_assets_.export_assets(file_name=var_12)
    export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    var_15 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_15
    )
    export_assets_.export_assets(file_name=var_15)
    var_18 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_18)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_15)
    export_assets_.export_assets(file_name=False, fields=set(), replace=True)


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
    export_assets_.export_assets(file_name=744.52, replace=var_2)
    var_4 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_4)
    var_6 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_6
    )
    var_8 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_8, file_path=(2928.18, False))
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_3
    )
    var_5 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_5
    )
    export_assets_.export_assets(file_name=var_5)
    var_8 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_8)
    export_assets_.export_assets(file_name=201.28)
    var_11 = set
    export_assets_.export_assets(file_name=var_11)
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_0)
    var_7 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_7
    )
    export_assets_.export_assets(file_name=var_7)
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    var_6 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_6)
    var_8 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    var_10 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_10, file_path=(2928.18, False))
    var_12 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_12
    )
    export_assets_.export_assets(file_name=var_12)
    var_15 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_15)
    export_assets_.export_assets(file_name=201.28)
    var_18 = set
    export_assets_.export_assets(file_name=var_18)
    export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    var_21 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_21)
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
    export_assets_.export_assets(file_name=744.52, replace=var_2)
    var_4 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    var_6 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    var_9 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    export_assets_.export_assets(file_name=var_9)
    var_12 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_12)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_9)
    var_16 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_16
    )
    export_assets_.export_assets(file_name=var_16)
    var_19 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_19)
    export_assets_.export_assets(file_name=201.28)
    var_22 = set
    export_assets_.export_assets(file_name=var_22)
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
    export_assets_.export_assets(file_name=744.52, replace=var_2)
    var_4 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    var_6 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    var_9 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    export_assets_.export_assets(file_name=var_9)
    var_12 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_12)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_9)
    var_16 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_16
    )
    export_assets_.export_assets(file_name=var_16)
    var_19 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_19)
    export_assets_.export_assets(file_name=201.28)
    var_22 = set
    export_assets_.export_assets(file_name=var_22)
    var_24 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_24
    )
    export_assets_.export_assets(file_name=var_24)
    var_27 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_27)
    export_assets_.export_assets(file_name=201.28)
    var_30 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_30)
    var_32 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_32
    )
    var_34 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_34, file_path=(2928.18, False))
    var_36 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_36)
    var_38 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_38
    )
    export_assets_.export_assets(file_name=var_38)
    var_41 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_41
    )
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
    export_assets_.export_assets(file_name=744.52, replace=var_2)
    var_4 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    var_6 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    var_8 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    export_assets_.export_assets(file_name=var_8)
    var_11 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_11)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_8)
    var_15 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_15
    )
    export_assets_.export_assets(file_name=var_15)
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
    export_assets_.export_assets(file_name=744.52, replace=var_2)
    var_4 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_4
    )
    var_6 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_6, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    var_9 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    var_12 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_12
    )
    export_assets_.export_assets(file_name=var_12)
    var_15 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_15)
    export_assets_.export_assets(file_name=201.28)
    var_18 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_18)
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    var_6 = set
    export_assets_.export_assets(file_name=var_6)
    var_8 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    export_assets_.export_assets(file_name=var_8)
    var_11 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_11)
    var_13 = export_assets_.export_assets(file_name=201.28)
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    var_6 = set
    export_assets_.export_assets(file_name=var_6)
    var_8 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_8)
    var_10 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_10
    )
    var_12 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_12, file_path=(2928.18, False))
    var_14 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_14)
    var_16 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_16
    )
    var_18 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_18)
    var_20 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_20
    )
    var_22 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_22, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    var_25 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_25
    )
    export_assets_.export_assets(file_name=var_25)
    var_28 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_28)
    export_assets_.export_assets(file_name=201.28)
    var_31 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_31
    )
    export_assets_.export_assets(file_name=var_31)
    var_34 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_34)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_31)
    var_38 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_38
    )
    export_assets_.export_assets(file_name=var_38)
    var_41 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_41
    )
    export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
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
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_1
    )
    export_assets_.export_assets(file_name=var_1)
    var_4 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_4)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_1)
    var_8 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    export_assets_.export_assets(file_name=var_8)
    var_11 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_11
    )
    export_assets_.export_assets(file_name=var_11)
    var_14 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_14)
    export_assets_.export_assets(file_name=201.28)
    var_17 = set
    export_assets_.export_assets(file_name=var_17)
    var_19 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_19
    )
    export_assets_.export_assets(file_name=var_19)
    var_22 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_22)
    export_assets_.export_assets(file_name=201.28)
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
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    export_assets_.export_assets(file_name=var_2)
    var_5 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_5)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_2)
    var_9 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_9)
    var_11 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_11
    )
    export_assets_.export_assets(file_name=var_11)
    var_14 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_14)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    var_18 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_18
    )
    export_assets_.export_assets(file_name=var_18)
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_3
    )
    var_5 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_5
    )
    export_assets_.export_assets(file_name=var_5)
    var_8 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_8)
    export_assets_.export_assets(file_name=201.28)
    var_11 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_11
    )
    export_assets_.export_assets(file_name=var_11)
    var_14 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_14)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_11)
    var_18 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_18)
    var_20 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_20
    )
    var_22 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_22, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    var_6 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_6
    )
    var_8 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_8
    )
    var_10 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_10)
    var_12 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_12
    )
    var_14 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_14, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    var_17 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_17)
    var_19 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_19
    )
    var_21 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_21, file_path=(2928.18, False))
    var_23 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_23)
    var_25 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_25
    )
    export_assets_.export_assets(file_name=var_25)
    var_28 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_28)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_25)
    var_32 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_32
    )
    export_assets_.export_assets(file_name=var_32)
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
    export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    var_3 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_3
    )
    var_5 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_5
    )
    export_assets_.export_assets(file_name=var_5)
    var_8 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_8)
    export_assets_.export_assets(file_name=201.28)
    var_11 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_11)
    var_13 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_13
    )
    var_15 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_15, file_path=(2928.18, False))
    var_17 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_17
    )
    export_assets_.export_assets(file_name=var_17)
    var_20 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_20)
    export_assets_.export_assets(file_name=201.28)
    var_23 = set
    export_assets_.export_assets(file_name=var_23)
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
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_2
    )
    export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    var_5 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_5
    )
    var_7 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_7)
    var_9 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    var_11 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_11, file_path=(2928.18, False))
    export_assets_.export_assets(
        file_name=complex(465.55, -71.858472), fields=(True, -660.9, 0)
    )
    var_14 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_14
    )
    export_assets_.export_assets(file_name=var_14)
    var_17 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_17
    )
    export_assets_.export_assets(file_name=var_17)
    var_20 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_20)
    export_assets_.export_assets(file_name=201.28)
    var_23 = set
    export_assets_.export_assets(file_name=var_23)
    var_25 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_25
    )
    export_assets_.export_assets(file_name=var_25)
    var_28 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_28)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_25)
    var_32 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_32)
    var_34 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_34
    )
    var_36 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_36, file_path=(2928.18, False))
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_3
    )
    export_assets_.export_assets(file_name=var_3)
    var_6 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_6)
    export_assets_.export_assets(file_name=201.28)
    var_9 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_9
    )
    var_11 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_11)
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
    export_assets_.export_assets(file_name=var_0)
    var_3 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_3)
    export_assets_.export_assets(file_name=201.28)
    var_6 = set
    export_assets_.export_assets(file_name=var_6)
    export_assets_.export_assets(
        file_name=-2863.39, fields={-637.07, False, True}, replace=False
    )
    var_9 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_9)
    var_11 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_11
    )
    var_13 = lambda *args, **kwargs: False
    export_assets_.export_assets(file_name=var_13, file_path=(2928.18, False))
    var_15 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_15
    )
    var_17 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_17
    )
    export_assets_.export_assets(file_name=var_17)
    var_20 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_20)
    export_assets_.export_assets(file_name=201.28)
    export_assets_.export_assets(file_name=var_17)
    var_24 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_24
    )
    export_assets_.export_assets(file_name=var_24)
    var_27 = bool
    export_assets_.export_assets(file_name=744.52, replace=var_27)
    export_assets_.export_assets(file_name=201.28)
    var_30 = object
    export_assets_.export_assets(
        file_name=b"\x1f2enX\x16", fields=set(), file_path=var_30
    )
    export_assets_.export_assets(file_name=var_30)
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
