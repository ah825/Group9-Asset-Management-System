#  This file was automatically generated using Pynguin.

import pytest
import sys
import src.search_assets

search_assets_ = sys.modules["src.search_assets"]


def test_0():
    var_0 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")


def test_1():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")


def test_2():
    var_0 = search_assets_.search_assets(query=-221.43)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")


def test_3():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=var_0)
    assert var_1 is False


def test_4():
    var_0 = search_assets_.search_assets(query=1852.46)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")


def test_5():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=var_0)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query={-311}, search_by=var_1, file_path=var_0)
    assert var_3 is False


def test_6():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=-221.43)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=1852.46)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=var_1)
    assert var_3 is False


def test_7():
    var_0 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")


def test_8():
    var_0 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=-221.43)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=1852.46)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=var_2)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=1852.46)
    assert var_6 is False
    var_7 = bool
    var_8 = search_assets_.search_assets(query=var_7)
    assert var_8 is False


def test_9():
    var_0 = search_assets_.search_assets(query=-221.43)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=-221.43)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=1852.46)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=var_3)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=1852.46)
    assert var_7 is False
    var_8 = bool
    var_9 = search_assets_.search_assets(query=var_8)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=-221.43)
    assert var_12 is False
    var_13 = search_assets_.search_assets(query=1852.46)
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=var_12)
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=False, file_path=var_15)
    assert var_16 is False
    var_17 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_17 is False
    var_18 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_18 is False
    var_19 = search_assets_.search_assets(query=False, file_path=var_18)
    assert var_19 is False
    var_20 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_20 is False
    var_21 = search_assets_.search_assets(
        query={-311}, search_by=var_19, file_path=var_18
    )
    assert var_21 is False
    var_22 = search_assets_.search_assets(query=var_18, file_path=None)
    assert var_22 is False


def test_10():
    var_0 = search_assets_.search_assets(query=(), file_path=3981.66)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")


def test_11():
    var_0 = search_assets_.search_assets(query=1852.46)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=var_1)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=-221.43)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=var_3, search_by=var_0)
    assert var_4 is False


def test_12():
    var_0 = str
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=var_0)
    assert var_1 is False


def test_13():
    var_0 = search_assets_.search_assets(query=-221.43)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=var_0)
    assert var_1 is False


def test_14():
    var_0 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=-221.43)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=1852.46)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=var_2)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=1852.46)
    assert var_6 is False
    var_7 = bool
    var_8 = search_assets_.search_assets(query=var_7)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=1852.46)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=False, file_path=var_10)
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=-221.43)
    assert var_12 is False
    var_13 = search_assets_.search_assets(query=var_12, search_by=var_9)
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=-221.43)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=1852.46)
    assert var_16 is False
    var_17 = search_assets_.search_assets(query=var_15)
    assert var_17 is False
    var_18 = search_assets_.search_assets(query=(), file_path=3981.66)
    assert var_18 is False
    var_19 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_19 is False
    var_20 = search_assets_.search_assets(query=var_15)
    assert var_20 is False


def test_15():
    var_0 = search_assets_.search_assets(query=-221.43)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=-221.43)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=1852.46)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=var_3)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=1852.46)
    assert var_7 is False
    var_8 = bool
    var_9 = search_assets_.search_assets(query=var_8)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=-221.43)
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=1852.46)
    assert var_12 is False
    var_13 = search_assets_.search_assets(query=var_11)
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_14 is False
    var_15 = search_assets_.search_assets(
        query=complex(-2713.42, -3932.334846), file_path=var_9
    )
    assert var_15 is False


def test_16():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=-221.43)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=var_1)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=(), file_path=3981.66)
    assert var_3 is False
    var_4 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=False, file_path=var_5)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query={-311}, search_by=var_6, file_path=var_5)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=1852.46)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=False, file_path=var_10)
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=-221.43)
    assert var_12 is False
    var_13 = search_assets_.search_assets(query=var_12, search_by=var_9)
    assert var_13 is False
    var_14 = str
    var_15 = search_assets_.search_assets(query=var_14)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_16 is False
    var_17 = search_assets_.search_assets(query=False, file_path=var_16)
    assert var_17 is False
    var_18 = search_assets_.search_assets(query=1852.46)
    assert var_18 is False
    var_19 = search_assets_.search_assets(query=var_14, file_path=var_16)
    assert var_19 is False


def test_17():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=var_0)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_2 is False
    var_3 = search_assets_.search_assets(
        query=b"\x1c\x8b\xca\xf3\xd3\xe4",
        file_path=b"r\xca-^A\x92D\xeaizs\x1b\x12\xf1\xd9\xc7",
    )
    assert var_3 is False


def test_18():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=var_0)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query={-311}, search_by=var_1, file_path=var_0)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=False, file_path=var_4)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=-221.43)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=1852.46)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=var_8)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=1852.46)
    assert var_12 is False
    var_13 = bool
    var_14 = search_assets_.search_assets(query=var_13)
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=False, file_path=var_15)
    assert var_16 is False
    var_17 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_17 is False
    var_18 = search_assets_.search_assets(
        query=b"\x1c\x8b\xca\xf3\xd3\xe4",
        file_path=b"r\xca-^A\x92D\xeaizs\x1b\x12\xf1\xd9\xc7",
    )
    assert var_18 is False
    var_19 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_19 is False
    var_20 = search_assets_.search_assets(query=-221.43)
    assert var_20 is False
    var_21 = search_assets_.search_assets(query=var_20)
    assert var_21 is False
    var_22 = search_assets_.search_assets(query=1852.46)
    assert var_22 is False
    var_23 = search_assets_.search_assets(query=set())
    assert var_23 is False


def test_19():
    var_0 = search_assets_.search_assets(query=-221.43)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=var_0)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=-221.43)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=1852.46)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=var_4)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=(), file_path=3981.66)
    assert var_7 is False
    var_8 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=False, file_path=var_9)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_11 is False
    var_12 = search_assets_.search_assets(
        query={-311}, search_by=var_10, file_path=var_9
    )
    assert var_12 is False
    var_13 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=1852.46)
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=False, file_path=var_15)
    assert var_16 is False
    var_17 = search_assets_.search_assets(query=-221.43)
    assert var_17 is False
    var_18 = search_assets_.search_assets(query=var_17, search_by=var_14)
    assert var_18 is False
    var_19 = search_assets_.search_assets(query=var_17)
    assert var_19 is False


def test_20():
    var_0 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=1852.46)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=False, file_path=var_2)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query={-311}, search_by=var_3, file_path=var_2)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=-221.43)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=1852.46)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=var_8)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=1852.46)
    assert var_12 is False
    var_13 = bool
    var_14 = search_assets_.search_assets(query=var_13)
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=(), file_path=3981.66)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_16 is False
    var_17 = search_assets_.search_assets(query=-221.43)
    assert var_17 is False
    var_18 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_18 is False
    var_19 = search_assets_.search_assets(query=False, file_path=var_18)
    assert var_19 is False
    var_20 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_20 is False
    var_21 = search_assets_.search_assets(query=-221.43)
    assert var_21 is False
    var_22 = search_assets_.search_assets(query=var_21)
    assert var_22 is False
    var_23 = search_assets_.search_assets(query=var_0)
    assert var_23 is False


def test_21():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=var_0)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query={-311}, search_by=var_1, file_path=var_0)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=-221.43)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=var_4)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=1852.46)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=False, file_path=var_7)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=-221.43)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=var_9, search_by=var_6)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=1852.46)
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=-221.43)
    assert var_12 is False
    var_13 = complex
    var_14 = search_assets_.search_assets(query=var_13, file_path=var_4)
    assert var_14 is False


def test_22():
    var_0 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=-221.43)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=1852.46)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=var_2)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=1852.46)
    assert var_6 is False
    var_7 = bool
    var_8 = search_assets_.search_assets(query=var_7)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=(), file_path=3981.66)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=False, file_path=var_10)
    assert var_11 is False
    var_12 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_12 is False
    var_13 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=-221.43)
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=var_14)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=1852.46)
    assert var_16 is False
    var_17 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_17 is False
    var_18 = search_assets_.search_assets(query=False, file_path=var_17)
    assert var_18 is False
    var_19 = search_assets_.search_assets(query=-221.43)
    assert var_19 is False
    var_20 = search_assets_.search_assets(query=var_19, search_by=var_16)
    assert var_20 is False
    var_21 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_21 is False
    var_22 = search_assets_.search_assets(query=-221.43)
    assert var_22 is False
    var_23 = str
    var_24 = search_assets_.search_assets(query=var_23)
    assert var_24 is False
    var_25 = search_assets_.search_assets(query=var_23)
    assert var_25 is False


def test_23():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=var_0)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=1852.46)
    assert var_4 is False
    var_5 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=var_1)
    assert var_6 is False


def test_24():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=var_1)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query={-311}, search_by=var_2, file_path=var_1)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=False, file_path=var_5)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=1852.46)
    assert var_9 is False
    var_10 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=var_6)
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=1852.46)
    assert var_12 is False
    var_13 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=False, file_path=var_13)
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=-221.43)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=var_15, search_by=var_12)
    assert var_16 is False
    var_17 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_17 is False
    var_18 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_18 is False
    var_19 = search_assets_.search_assets(query=-221.43)
    assert var_19 is False
    var_20 = search_assets_.search_assets(query=1852.46)
    assert var_20 is False
    var_21 = search_assets_.search_assets(query=var_19)
    assert var_21 is False
    var_22 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_22 is False
    var_23 = search_assets_.search_assets(query=1852.46)
    assert var_23 is False
    var_24 = bool
    var_25 = search_assets_.search_assets(query=var_24)
    assert var_25 is False
    var_26 = search_assets_.search_assets(query=var_9)
    assert var_26 is False


def test_25():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=1852.46)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=-221.43)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=var_2)
    assert var_3 is False


@pytest.mark.xfail(strict=True)
def test_26():
    search_assets_.search_assets_menu()


@pytest.mark.xfail(strict=True)
def test_27():
    search_assets_.search_assets_menu()


@pytest.mark.xfail(strict=True)
def test_28():
    search_assets_.search_assets_menu(file_path="AxJ=_9{lfpOTI")


@pytest.mark.xfail(strict=True)
def test_29():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    search_assets_.search_assets_menu()


def test_30():
    var_0 = search_assets_.search_assets(query=complex(-661.802896, 4884.263))
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")


@pytest.mark.xfail(strict=True)
def test_31():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    search_assets_.search_assets_menu(file_path=complex(2226.9971266, -2250.2423))


@pytest.mark.xfail(strict=True)
def test_32():
    var_0 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    search_assets_.search_assets_menu()


@pytest.mark.xfail(strict=True)
def test_33():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=-221.43)
    assert var_1 is False
    search_assets_.search_assets_menu(file_path=var_0)


@pytest.mark.xfail(strict=True)
def test_34():
    var_0 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=-221.43)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=1852.46)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=var_3)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=1852.46)
    assert var_7 is False
    var_8 = bool
    var_9 = search_assets_.search_assets(query=var_8)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=False, file_path=var_10)
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_12 is False
    var_13 = search_assets_.search_assets(
        query={-311}, search_by=var_11, file_path=var_10
    )
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=-221.43)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=1852.46)
    assert var_16 is False
    var_17 = search_assets_.search_assets(query=var_15)
    assert var_17 is False
    var_18 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_18 is False
    var_19 = search_assets_.search_assets(query=False, file_path=var_18)
    assert var_19 is False
    var_20 = search_assets_.search_assets(query=-221.43)
    assert var_20 is False
    var_21 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_21 is False
    var_22 = search_assets_.search_assets(query=1852.46)
    assert var_22 is False
    var_23 = search_assets_.search_assets(query=(), file_path=3981.66)
    assert var_23 is False
    var_24 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_24 is False
    search_assets_.search_assets_menu()


@pytest.mark.xfail(strict=True)
def test_35():
    var_0 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=-221.43)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=-221.43)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=1852.46)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=var_4)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=1852.46)
    assert var_8 is False
    var_9 = bool
    var_10 = search_assets_.search_assets(query=var_9)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=(), file_path=3981.66)
    assert var_11 is False
    search_assets_.search_assets_menu()


@pytest.mark.xfail(strict=True)
def test_36():
    var_0 = search_assets_.search_assets(query=1852.46)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=-221.43)
    assert var_1 is False
    var_2 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=False, file_path=var_3)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query={-311}, search_by=var_4, file_path=var_3)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=False, file_path=var_9)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_12 is False
    var_13 = search_assets_.search_assets(query=-221.43)
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=1852.46)
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=var_13)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_16 is False
    var_17 = search_assets_.search_assets(query=1852.46)
    assert var_17 is False
    var_18 = bool
    var_19 = search_assets_.search_assets(query=var_18)
    assert var_19 is False
    var_20 = search_assets_.search_assets(query=(), file_path=3981.66)
    assert var_20 is False
    var_21 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_21 is False
    var_22 = search_assets_.search_assets(query=-221.43)
    assert var_22 is False
    var_23 = search_assets_.search_assets(query=1852.46)
    assert var_23 is False
    var_24 = search_assets_.search_assets(query=var_22)
    assert var_24 is False
    search_assets_.search_assets_menu(file_path=True)


def test_37():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=var_0)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query={-311}, search_by=var_1, file_path=var_0)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=-221.43)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_5 is False
    var_6 = abs
    var_7 = search_assets_.search_assets(query=var_6)
    assert var_7 is False


@pytest.mark.xfail(strict=True)
def test_38():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=1852.46)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=False, file_path=var_2)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=-221.43)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=1852.46)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=var_6)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=1852.46)
    assert var_10 is False
    var_11 = bool
    var_12 = search_assets_.search_assets(query=var_11)
    assert var_12 is False
    var_13 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=-221.43)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=var_15)
    assert var_16 is False
    var_17 = search_assets_.search_assets(query=-221.43)
    assert var_17 is False
    search_assets_.search_assets_menu()


def test_39():
    var_0 = search_assets_.search_assets(query=-221.43)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=-221.43)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=var_1)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=False, file_path=var_4)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=-221.43)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=1852.46)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=var_8)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=1852.46)
    assert var_12 is False
    var_13 = bool
    var_14 = search_assets_.search_assets(query=var_13)
    assert var_14 is False
    var_15 = str
    var_16 = search_assets_.search_assets(query=var_15)
    assert var_16 is False
    var_17 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_17 is False
    var_18 = search_assets_.search_assets(query=-221.43)
    assert var_18 is False
    var_19 = search_assets_.search_assets(query=1852.46)
    assert var_19 is False
    var_20 = search_assets_.search_assets(query=var_18)
    assert var_20 is False
    var_21 = search_assets_.search_assets(query=False, file_path=var_6)
    assert var_21 is False


@pytest.mark.xfail(strict=True)
def test_40():
    var_0 = search_assets_.search_assets(query=(), file_path=3981.66)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = str
    var_2 = search_assets_.search_assets(query=var_1)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=-221.43)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=var_4)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=False, file_path=var_6)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=1852.46)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=False, file_path=var_10)
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=-221.43)
    assert var_12 is False
    var_13 = search_assets_.search_assets(query=var_12, search_by=var_9)
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=1852.46)
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_16 is False
    var_17 = search_assets_.search_assets(query=-221.43)
    assert var_17 is False
    var_18 = search_assets_.search_assets(query=1852.46)
    assert var_18 is False
    var_19 = search_assets_.search_assets(query=var_17)
    assert var_19 is False
    var_20 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_20 is False
    var_21 = search_assets_.search_assets(query=1852.46)
    assert var_21 is False
    var_22 = bool
    var_23 = search_assets_.search_assets(query=var_22)
    assert var_23 is False
    search_assets_.search_assets_menu(file_path=var_3)


@pytest.mark.xfail(strict=True)
def test_41():
    var_0 = search_assets_.search_assets(query=1852.46)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=(), file_path=3981.66)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=-221.43)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=-221.43)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=var_4)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=1852.46)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=False, file_path=var_7)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=-221.43)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=var_9, search_by=var_6)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_11 is False
    search_assets_.search_assets_menu()


@pytest.mark.xfail(strict=True)
def test_42():
    var_0 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=-221.43)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=1852.46)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=var_2)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=-221.43)
    assert var_5 is False
    var_6 = str
    var_7 = search_assets_.search_assets(query=var_6)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=False, file_path=var_8)
    assert var_9 is False
    search_assets_.search_assets_menu()


@pytest.mark.xfail(strict=True)
def test_43():
    var_0 = search_assets_.search_assets(query=-221.43)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    search_assets_.search_assets_menu()


@pytest.mark.xfail(strict=True)
def test_44():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=var_0)
    assert var_1 is False
    var_2 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=-221.43)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=1852.46)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=var_4)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=-221.43)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=(), file_path=3981.66)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=1852.46)
    assert var_11 is False
    var_12 = str
    var_13 = search_assets_.search_assets(query=var_12)
    assert var_13 is False
    search_assets_.search_assets_menu()


@pytest.mark.xfail(strict=True)
def test_45():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=var_0)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=-221.43)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=1852.46)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=var_4)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=1852.46)
    assert var_8 is False
    var_9 = bool
    var_10 = search_assets_.search_assets(query=var_9)
    assert var_10 is False
    var_11 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=1852.46)
    assert var_12 is False
    var_13 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=False, file_path=var_13)
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=-221.43)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=var_15, search_by=var_12)
    assert var_16 is False
    search_assets_.search_assets_menu(file_path=b"\x91\x93a\xc9\xc0")


@pytest.mark.xfail(strict=True)
def test_46():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=-221.43)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=var_1)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=1852.46)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=False, file_path=var_4)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=-221.43)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=var_6, search_by=var_3)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=(), file_path=3981.66)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=-221.43)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=-221.43)
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=1852.46)
    assert var_12 is False
    var_13 = search_assets_.search_assets(query=var_11)
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=1852.46)
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=False, file_path=var_15)
    assert var_16 is False
    var_17 = str
    var_18 = search_assets_.search_assets(query=var_17)
    assert var_18 is False
    var_19 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_19 is False
    search_assets_.search_assets_menu(file_path=var_13)


@pytest.mark.xfail(strict=True)
def test_47():
    var_0 = search_assets_.search_assets(query=1852.46)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=var_1)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=-221.43)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=var_3, search_by=var_0)
    assert var_4 is False
    var_5 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=-221.43)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=1852.46)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=var_8)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=1852.46)
    assert var_12 is False
    var_13 = bool
    var_14 = search_assets_.search_assets(query=var_13)
    assert var_14 is False
    search_assets_.search_assets_menu(file_path=var_6)


@pytest.mark.xfail(strict=True)
def test_48():
    var_0 = search_assets_.search_assets(query=-221.43)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=var_0)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_2 is False
    var_3 = str
    var_4 = search_assets_.search_assets(query=var_3)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=-221.43)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=1852.46)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=var_7)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=1852.46)
    assert var_11 is False
    var_12 = bool
    var_13 = search_assets_.search_assets(query=var_12)
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=-221.43)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=1852.46)
    assert var_16 is False
    var_17 = search_assets_.search_assets(query=var_15)
    assert var_17 is False
    var_18 = search_assets_.search_assets(
        query="\\i\x0c_,0=", search_by=-1688, file_path=2201
    )
    assert var_18 is False
    var_19 = search_assets_.search_assets(query=1852.46)
    assert var_19 is False
    var_20 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_20 is False
    var_21 = search_assets_.search_assets(query=False, file_path=var_20)
    assert var_21 is False
    var_22 = search_assets_.search_assets(query=-221.43)
    assert var_22 is False
    var_23 = search_assets_.search_assets(query=var_22, search_by=var_19)
    assert var_23 is False
    var_24 = search_assets_.search_assets(query=1852.46)
    assert var_24 is False
    var_25 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_25 is False
    var_26 = search_assets_.search_assets(query=False, file_path=var_25)
    assert var_26 is False
    var_27 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_27 is False
    search_assets_.search_assets_menu(file_path=var_12)


@pytest.mark.xfail(strict=True)
def test_49():
    var_0 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=-221.43)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=1852.46)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=var_2)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=1852.46)
    assert var_6 is False
    var_7 = bool
    var_8 = search_assets_.search_assets(query=var_7)
    assert var_8 is False
    var_9 = str
    var_10 = search_assets_.search_assets(query=var_9)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=-221.43)
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_12 is False
    var_13 = search_assets_.search_assets(query=-221.43)
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=1852.46)
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=var_13)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_16 is False
    var_17 = search_assets_.search_assets(query=False, file_path=var_16)
    assert var_17 is False
    var_18 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_18 is False
    var_19 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_19 is False
    var_20 = search_assets_.search_assets(query=False, file_path=var_19)
    assert var_20 is False
    var_21 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_21 is False
    var_22 = search_assets_.search_assets(
        query={-311}, search_by=var_20, file_path=var_19
    )
    assert var_22 is False
    var_23 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_23 is False
    search_assets_.search_assets_menu()


def test_50():
    var_0 = search_assets_.search_assets(query=1852.46)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=-221.43)
    assert var_1 is False
    var_2 = lambda *args, **kwargs: [561.04]
    var_3 = search_assets_.search_assets(query=var_2)
    assert var_3 is False


def test_51():
    var_0 = search_assets_.search_assets(query=1852.46)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=var_1)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=-221.43)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=var_3, search_by=var_0)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=False, file_path=var_5)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=-221.43)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=var_7)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=False, file_path=var_9)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_11 is False
    var_12 = search_assets_.search_assets(
        query=b"\x1c\x8b\xca\xf3\xd3\xe4",
        file_path=b"r\xca-^A\x92D\xeaizs\x1b\x12\xf1\xd9\xc7",
    )
    assert var_12 is False
    var_13 = search_assets_.search_assets
    var_14 = search_assets_.search_assets(query=[], file_path=var_13)
    assert var_14 is False


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=-221.43)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=1852.46)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=var_2)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=False, file_path=var_5)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=False, file_path=var_7)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_9 is False
    var_10 = search_assets_.search_assets(
        query={-311}, search_by=var_8, file_path=var_7
    )
    assert var_10 is False
    search_assets_.search_assets_menu()


@pytest.mark.xfail(strict=True)
def test_53():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=var_0)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_2 is False
    var_3 = search_assets_.search_assets(
        query=b"\x1c\x8b\xca\xf3\xd3\xe4",
        file_path=b"r\xca-^A\x92D\xeaizs\x1b\x12\xf1\xd9\xc7",
    )
    assert var_3 is False
    search_assets_.search_assets_menu(file_path=var_2)


@pytest.mark.xfail(strict=True)
def test_54():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=var_0)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query={-311}, search_by=var_1, file_path=var_0)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=-221.43)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=(), file_path=3981.66)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=-221.43)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=1852.46)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=var_7)
    assert var_9 is False
    search_assets_.search_assets_menu()


@pytest.mark.xfail(strict=True)
def test_55():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=var_0)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query={-311}, search_by=var_1, file_path=var_0)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=-221.43)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=1852.46)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=var_6)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=1852.46)
    assert var_10 is False
    var_11 = bool
    var_12 = search_assets_.search_assets(query=var_11)
    assert var_12 is False
    var_13 = search_assets_.search_assets(query=-221.43)
    assert var_13 is False
    search_assets_.search_assets_menu(file_path=2547)


@pytest.mark.xfail(strict=True)
def test_56():
    var_0 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=-221.43)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=1852.46)
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=var_2)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=1852.46)
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=False, file_path=var_6)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query={-311}, search_by=var_7, file_path=var_6)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=1852.46)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_11 is False
    var_12 = search_assets_.search_assets(query=False, file_path=var_11)
    assert var_12 is False
    var_13 = search_assets_.search_assets(query=-221.43)
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=var_13, search_by=var_10)
    assert var_14 is False
    var_15 = str
    var_16 = search_assets_.search_assets(query=var_15)
    assert var_16 is False
    search_assets_.search_assets_menu()


def test_57():
    var_0 = search_assets_.search_assets(query=-221.43)
    assert var_0 is False
    assert search_assets_.SEARCH_FIELDS == ("name", "asset_id")
    var_1 = search_assets_.search_assets(query=-221.43)
    assert var_1 is False
    var_2 = search_assets_.search_assets(query=var_1)
    assert var_2 is False
    var_3 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_3 is False
    var_4 = search_assets_.search_assets(query=(), file_path=3981.66)
    assert var_4 is False
    var_5 = search_assets_.search_assets(query=set(), file_path="utf-8")
    assert var_5 is False
    var_6 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_6 is False
    var_7 = search_assets_.search_assets(query=-221.43)
    assert var_7 is False
    var_8 = search_assets_.search_assets(query=1852.46)
    assert var_8 is False
    var_9 = search_assets_.search_assets(query=var_7)
    assert var_9 is False
    var_10 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_10 is False
    var_11 = search_assets_.search_assets(query=1852.46)
    assert var_11 is False
    var_12 = bool
    var_13 = search_assets_.search_assets(query=var_12)
    assert var_13 is False
    var_14 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_14 is False
    var_15 = search_assets_.search_assets(query=False, file_path=var_14)
    assert var_15 is False
    var_16 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_16 is False
    var_17 = search_assets_.search_assets(
        query=b"\x1c\x8b\xca\xf3\xd3\xe4",
        file_path=b"r\xca-^A\x92D\xeaizs\x1b\x12\xf1\xd9\xc7",
    )
    assert var_17 is False
    var_18 = search_assets_.search_assets(query=1852.46)
    assert var_18 is False
    var_19 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_19 is False
    var_20 = search_assets_.search_assets(query=False, file_path=var_19)
    assert var_20 is False
    var_21 = search_assets_.search_assets(query=False, file_path=2352.19)
    assert var_21 is False
    var_22 = search_assets_.search_assets(
        query={-311}, search_by=var_20, file_path=var_19
    )
    assert var_22 is False
    var_23 = search_assets_.search_assets(query=var_12)
    assert var_23 is False
