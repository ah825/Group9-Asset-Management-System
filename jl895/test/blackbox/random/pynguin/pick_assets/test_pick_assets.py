#  This file was automatically generated using Pynguin.

import random as _pynguin_random
import pytest
import weakref as _pynguin_weakref

_pynguin_orig_seed = getattr(
    _pynguin_random.Random.seed, "__pynguin_orig__", _pynguin_random.Random.seed
)
_pynguin_tracked = _pynguin_weakref.WeakSet()


def _pynguin_deterministic_seed(self, x=None):
    if x is None:
        x = 3095
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
import sys
import src.pick_assets

pick_assets_ = sys.modules["src.pick_assets"]


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(3095)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(3095)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_0 is False


def test_1():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False


def test_2():
    var_0 = pick_assets_.pick_assets(count=-221.43)
    assert var_0 is False


def test_3():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=var_0)
    assert var_1 is False


def test_4():
    var_0 = pick_assets_.pick_assets(count=1852.46)
    assert var_0 is False


def test_5():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=var_0)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count={-311}, location=var_1, file_path=var_0)
    assert var_3 is False


def test_6():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=-221.43)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=1852.46)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=var_1)
    assert var_3 is False


def test_7():
    var_0 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_0 is False


def test_8():
    var_0 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=-221.43)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=1852.46)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=var_2)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=1852.46)
    assert var_6 is False
    var_7 = bool
    var_8 = pick_assets_.pick_assets(count=var_7)
    assert var_8 is False


def test_9():
    var_0 = pick_assets_.pick_assets(count=-221.43)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=-221.43)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=1852.46)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=var_3)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=1852.46)
    assert var_7 is False
    var_8 = bool
    var_9 = pick_assets_.pick_assets(count=var_8)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=-221.43)
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(count=1852.46)
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=var_12)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=False, file_path=var_15)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_17 is False
    var_18 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_18 is False
    var_19 = pick_assets_.pick_assets(count=False, file_path=var_18)
    assert var_19 is False
    var_20 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_20 is False
    var_21 = pick_assets_.pick_assets(count={-311}, location=var_19, file_path=var_18)
    assert var_21 is False
    var_22 = pick_assets_.pick_assets(count=var_18, file_path=None)
    assert var_22 is False


def test_10():
    var_0 = pick_assets_.pick_assets(count=(), file_path=3981.66)
    assert var_0 is False


def test_11():
    var_0 = pick_assets_.pick_assets(count=1852.46)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=var_1)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=-221.43)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=var_3, location=var_0)
    assert var_4 is False


def test_12():
    var_0 = str
    var_1 = pick_assets_.pick_assets(count=var_0)
    assert var_1 is False


def test_13():
    var_0 = pick_assets_.pick_assets(count=-221.43)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=var_0)
    assert var_1 is False


def test_14():
    var_0 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=-221.43)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=1852.46)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=var_2)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=1852.46)
    assert var_6 is False
    var_7 = bool
    var_8 = pick_assets_.pick_assets(count=var_7)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=1852.46)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=False, file_path=var_10)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=-221.43)
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(count=var_12, location=var_9)
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=-221.43)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=1852.46)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(count=var_15)
    assert var_17 is False
    var_18 = pick_assets_.pick_assets(count=(), file_path=3981.66)
    assert var_18 is False
    var_19 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_19 is False
    var_20 = pick_assets_.pick_assets(count=var_15)
    assert var_20 is False


def test_15():
    var_0 = pick_assets_.pick_assets(count=-221.43)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=-221.43)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=1852.46)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=var_3)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=1852.46)
    assert var_7 is False
    var_8 = bool
    var_9 = pick_assets_.pick_assets(count=var_8)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=-221.43)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=1852.46)
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(count=var_11)
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(
        count=complex(-2713.42, -3932.334846), file_path=var_9
    )
    assert var_15 is False


def test_16():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=-221.43)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=var_1)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=(), file_path=3981.66)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=False, file_path=var_5)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count={-311}, location=var_6, file_path=var_5)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=1852.46)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=False, file_path=var_10)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=-221.43)
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(count=var_12, location=var_9)
    assert var_13 is False
    var_14 = str
    var_15 = pick_assets_.pick_assets(count=var_14)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(count=False, file_path=var_16)
    assert var_17 is False
    var_18 = pick_assets_.pick_assets(count=1852.46)
    assert var_18 is False
    var_19 = pick_assets_.pick_assets(count=var_14, file_path=var_16)
    assert var_19 is False


def test_17():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=var_0)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(
        count=b"\x1c\x8b\xca\xf3\xd3\xe4",
        file_path=b"r\xca-^A\x92D\xeaizs\x1b\x12\xf1\xd9\xc7",
    )
    assert var_3 is False


def test_18():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=var_0)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count={-311}, location=var_1, file_path=var_0)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=False, file_path=var_4)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=-221.43)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=1852.46)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=var_8)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=1852.46)
    assert var_12 is False
    var_13 = bool
    var_14 = pick_assets_.pick_assets(count=var_13)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=False, file_path=var_15)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_17 is False
    var_18 = pick_assets_.pick_assets(
        count=b"\x1c\x8b\xca\xf3\xd3\xe4",
        file_path=b"r\xca-^A\x92D\xeaizs\x1b\x12\xf1\xd9\xc7",
    )
    assert var_18 is False
    var_19 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_19 is False
    var_20 = pick_assets_.pick_assets(count=-221.43)
    assert var_20 is False
    var_21 = pick_assets_.pick_assets(count=var_20)
    assert var_21 is False
    var_22 = pick_assets_.pick_assets(count=1852.46)
    assert var_22 is False
    var_23 = pick_assets_.pick_assets(count=set())
    assert var_23 is False


def test_19():
    var_0 = pick_assets_.pick_assets(count=-221.43)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=var_0)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=-221.43)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=1852.46)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=var_4)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=(), file_path=3981.66)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=False, file_path=var_9)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count={-311}, location=var_10, file_path=var_9)
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=1852.46)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=False, file_path=var_15)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(count=-221.43)
    assert var_17 is False
    var_18 = pick_assets_.pick_assets(count=var_17, location=var_14)
    assert var_18 is False
    var_19 = pick_assets_.pick_assets(count=var_17)
    assert var_19 is False


def test_20():
    var_0 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=1852.46)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=False, file_path=var_2)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count={-311}, location=var_3, file_path=var_2)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=-221.43)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=1852.46)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=var_8)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=1852.46)
    assert var_12 is False
    var_13 = bool
    var_14 = pick_assets_.pick_assets(count=var_13)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=(), file_path=3981.66)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(count=-221.43)
    assert var_17 is False
    var_18 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_18 is False
    var_19 = pick_assets_.pick_assets(count=False, file_path=var_18)
    assert var_19 is False
    var_20 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_20 is False
    var_21 = pick_assets_.pick_assets(count=-221.43)
    assert var_21 is False
    var_22 = pick_assets_.pick_assets(count=var_21)
    assert var_22 is False
    var_23 = pick_assets_.pick_assets(count=var_0)
    assert var_23 is False


def test_21():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=var_0)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count={-311}, location=var_1, file_path=var_0)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=-221.43)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=var_4)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=1852.46)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=False, file_path=var_7)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=-221.43)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=var_9, location=var_6)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=1852.46)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=-221.43)
    assert var_12 is False
    var_13 = complex
    var_14 = pick_assets_.pick_assets(count=var_13, file_path=var_4)
    assert var_14 is False


def test_22():
    var_0 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=-221.43)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=1852.46)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=var_2)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=1852.46)
    assert var_6 is False
    var_7 = bool
    var_8 = pick_assets_.pick_assets(count=var_7)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=(), file_path=3981.66)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=False, file_path=var_10)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=-221.43)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=var_14)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=1852.46)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_17 is False
    var_18 = pick_assets_.pick_assets(count=False, file_path=var_17)
    assert var_18 is False
    var_19 = pick_assets_.pick_assets(count=-221.43)
    assert var_19 is False
    var_20 = pick_assets_.pick_assets(count=var_19, location=var_16)
    assert var_20 is False
    var_21 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_21 is False
    var_22 = pick_assets_.pick_assets(count=-221.43)
    assert var_22 is False
    var_23 = str
    var_24 = pick_assets_.pick_assets(count=var_23)
    assert var_24 is False
    var_25 = pick_assets_.pick_assets(count=var_23)
    assert var_25 is False


def test_23():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=var_0)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=1852.46)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=var_1)
    assert var_6 is False


def test_24():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=var_1)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count={-311}, location=var_2, file_path=var_1)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=False, file_path=var_5)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=1852.46)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=var_6)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=1852.46)
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=False, file_path=var_13)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=-221.43)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=var_15, location=var_12)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_17 is False
    var_18 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_18 is False
    var_19 = pick_assets_.pick_assets(count=-221.43)
    assert var_19 is False
    var_20 = pick_assets_.pick_assets(count=1852.46)
    assert var_20 is False
    var_21 = pick_assets_.pick_assets(count=var_19)
    assert var_21 is False
    var_22 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_22 is False
    var_23 = pick_assets_.pick_assets(count=1852.46)
    assert var_23 is False
    var_24 = bool
    var_25 = pick_assets_.pick_assets(count=var_24)
    assert var_25 is False
    var_26 = pick_assets_.pick_assets(count=var_9)
    assert var_26 is False


def test_25():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=1852.46)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=-221.43)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=var_2)
    assert var_3 is False


@pytest.mark.xfail(strict=True)
def test_26():
    pick_assets_.pick_assets_menu()


@pytest.mark.xfail(strict=True)
def test_27():
    pick_assets_.pick_assets_menu()


@pytest.mark.xfail(strict=True)
def test_28():
    pick_assets_.pick_assets_menu(file_path="AxJ=_9{lfpOTI")


@pytest.mark.xfail(strict=True)
def test_29():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    pick_assets_.pick_assets_menu()


def test_30():
    var_0 = pick_assets_.pick_assets(count=complex(-661.802896, 4884.263))
    assert var_0 is False


@pytest.mark.xfail(strict=True)
def test_31():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    pick_assets_.pick_assets_menu(file_path=complex(2226.9971266, -2250.2423))


@pytest.mark.xfail(strict=True)
def test_32():
    var_0 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_0 is False
    pick_assets_.pick_assets_menu()


@pytest.mark.xfail(strict=True)
def test_33():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=-221.43)
    assert var_1 is False
    pick_assets_.pick_assets_menu(file_path=var_0)


@pytest.mark.xfail(strict=True)
def test_34():
    var_0 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=-221.43)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=1852.46)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=var_3)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=1852.46)
    assert var_7 is False
    var_8 = bool
    var_9 = pick_assets_.pick_assets(count=var_8)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=False, file_path=var_10)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(count={-311}, location=var_11, file_path=var_10)
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=-221.43)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=1852.46)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(count=var_15)
    assert var_17 is False
    var_18 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_18 is False
    var_19 = pick_assets_.pick_assets(count=False, file_path=var_18)
    assert var_19 is False
    var_20 = pick_assets_.pick_assets(count=-221.43)
    assert var_20 is False
    var_21 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_21 is False
    var_22 = pick_assets_.pick_assets(count=1852.46)
    assert var_22 is False
    var_23 = pick_assets_.pick_assets(count=(), file_path=3981.66)
    assert var_23 is False
    var_24 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_24 is False
    pick_assets_.pick_assets_menu()


@pytest.mark.xfail(strict=True)
def test_35():
    var_0 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=-221.43)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=-221.43)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=1852.46)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=var_4)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=1852.46)
    assert var_8 is False
    var_9 = bool
    var_10 = pick_assets_.pick_assets(count=var_9)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=(), file_path=3981.66)
    assert var_11 is False
    pick_assets_.pick_assets_menu()


@pytest.mark.xfail(strict=True)
def test_36():
    var_0 = pick_assets_.pick_assets(count=1852.46)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=-221.43)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=False, file_path=var_3)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count={-311}, location=var_4, file_path=var_3)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=False, file_path=var_9)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(count=-221.43)
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=1852.46)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=var_13)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(count=1852.46)
    assert var_17 is False
    var_18 = bool
    var_19 = pick_assets_.pick_assets(count=var_18)
    assert var_19 is False
    var_20 = pick_assets_.pick_assets(count=(), file_path=3981.66)
    assert var_20 is False
    var_21 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_21 is False
    var_22 = pick_assets_.pick_assets(count=-221.43)
    assert var_22 is False
    var_23 = pick_assets_.pick_assets(count=1852.46)
    assert var_23 is False
    var_24 = pick_assets_.pick_assets(count=var_22)
    assert var_24 is False
    pick_assets_.pick_assets_menu(file_path=True)


def test_37():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=var_0)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count={-311}, location=var_1, file_path=var_0)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=-221.43)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_5 is False
    var_6 = abs
    var_7 = pick_assets_.pick_assets(count=var_6)
    assert var_7 is False


@pytest.mark.xfail(strict=True)
def test_38():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=1852.46)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=False, file_path=var_2)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=-221.43)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=1852.46)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=var_6)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=1852.46)
    assert var_10 is False
    var_11 = bool
    var_12 = pick_assets_.pick_assets(count=var_11)
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=-221.43)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=var_15)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(count=-221.43)
    assert var_17 is False
    pick_assets_.pick_assets_menu()


def test_39():
    var_0 = pick_assets_.pick_assets(count=-221.43)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=-221.43)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=var_1)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=False, file_path=var_4)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=-221.43)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=1852.46)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=var_8)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=1852.46)
    assert var_12 is False
    var_13 = bool
    var_14 = pick_assets_.pick_assets(count=var_13)
    assert var_14 is False
    var_15 = str
    var_16 = pick_assets_.pick_assets(count=var_15)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_17 is False
    var_18 = pick_assets_.pick_assets(count=-221.43)
    assert var_18 is False
    var_19 = pick_assets_.pick_assets(count=1852.46)
    assert var_19 is False
    var_20 = pick_assets_.pick_assets(count=var_18)
    assert var_20 is False
    var_21 = pick_assets_.pick_assets(count=False, file_path=var_6)
    assert var_21 is False


@pytest.mark.xfail(strict=True)
def test_40():
    var_0 = pick_assets_.pick_assets(count=(), file_path=3981.66)
    assert var_0 is False
    var_1 = str
    var_2 = pick_assets_.pick_assets(count=var_1)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=-221.43)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=var_4)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=False, file_path=var_6)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=1852.46)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=False, file_path=var_10)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=-221.43)
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(count=var_12, location=var_9)
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=1852.46)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(count=-221.43)
    assert var_17 is False
    var_18 = pick_assets_.pick_assets(count=1852.46)
    assert var_18 is False
    var_19 = pick_assets_.pick_assets(count=var_17)
    assert var_19 is False
    var_20 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_20 is False
    var_21 = pick_assets_.pick_assets(count=1852.46)
    assert var_21 is False
    var_22 = bool
    var_23 = pick_assets_.pick_assets(count=var_22)
    assert var_23 is False
    pick_assets_.pick_assets_menu(file_path=var_3)


@pytest.mark.xfail(strict=True)
def test_41():
    var_0 = pick_assets_.pick_assets(count=1852.46)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=(), file_path=3981.66)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=-221.43)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=-221.43)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=var_4)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=1852.46)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=False, file_path=var_7)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=-221.43)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=var_9, location=var_6)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_11 is False
    pick_assets_.pick_assets_menu()


@pytest.mark.xfail(strict=True)
def test_42():
    var_0 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=-221.43)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=1852.46)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=var_2)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=-221.43)
    assert var_5 is False
    var_6 = str
    var_7 = pick_assets_.pick_assets(count=var_6)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=False, file_path=var_8)
    assert var_9 is False
    pick_assets_.pick_assets_menu()


@pytest.mark.xfail(strict=True)
def test_43():
    var_0 = pick_assets_.pick_assets(count=-221.43)
    assert var_0 is False
    pick_assets_.pick_assets_menu()


@pytest.mark.xfail(strict=True)
def test_44():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=var_0)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=-221.43)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=1852.46)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=var_4)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=-221.43)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=(), file_path=3981.66)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=1852.46)
    assert var_11 is False
    var_12 = str
    var_13 = pick_assets_.pick_assets(count=var_12)
    assert var_13 is False
    pick_assets_.pick_assets_menu()


@pytest.mark.xfail(strict=True)
def test_45():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=var_0)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=-221.43)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=1852.46)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=var_4)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=1852.46)
    assert var_8 is False
    var_9 = bool
    var_10 = pick_assets_.pick_assets(count=var_9)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=1852.46)
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=False, file_path=var_13)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=-221.43)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=var_15, location=var_12)
    assert var_16 is False
    pick_assets_.pick_assets_menu(file_path=b"\x91\x93a\xc9\xc0")


@pytest.mark.xfail(strict=True)
def test_46():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=-221.43)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=var_1)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=1852.46)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=False, file_path=var_4)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=-221.43)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=var_6, location=var_3)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=(), file_path=3981.66)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=-221.43)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=-221.43)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=1852.46)
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(count=var_11)
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=1852.46)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=False, file_path=var_15)
    assert var_16 is False
    var_17 = str
    var_18 = pick_assets_.pick_assets(count=var_17)
    assert var_18 is False
    var_19 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_19 is False
    pick_assets_.pick_assets_menu(file_path=var_13)


@pytest.mark.xfail(strict=True)
def test_47():
    var_0 = pick_assets_.pick_assets(count=1852.46)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=var_1)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=-221.43)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=var_3, location=var_0)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=-221.43)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=1852.46)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=var_8)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=1852.46)
    assert var_12 is False
    var_13 = bool
    var_14 = pick_assets_.pick_assets(count=var_13)
    assert var_14 is False
    pick_assets_.pick_assets_menu(file_path=var_6)


@pytest.mark.xfail(strict=True)
def test_48():
    var_0 = pick_assets_.pick_assets(count=-221.43)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=var_0)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_2 is False
    var_3 = str
    var_4 = pick_assets_.pick_assets(count=var_3)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=-221.43)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=1852.46)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=var_7)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=1852.46)
    assert var_11 is False
    var_12 = bool
    var_13 = pick_assets_.pick_assets(count=var_12)
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=-221.43)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=1852.46)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(count=var_15)
    assert var_17 is False
    var_18 = pick_assets_.pick_assets(
        count="\\i\x0c_,0=", location=-1688, file_path=2201
    )
    assert var_18 is False
    var_19 = pick_assets_.pick_assets(count=1852.46)
    assert var_19 is False
    var_20 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_20 is False
    var_21 = pick_assets_.pick_assets(count=False, file_path=var_20)
    assert var_21 is False
    var_22 = pick_assets_.pick_assets(count=-221.43)
    assert var_22 is False
    var_23 = pick_assets_.pick_assets(count=var_22, location=var_19)
    assert var_23 is False
    var_24 = pick_assets_.pick_assets(count=1852.46)
    assert var_24 is False
    var_25 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_25 is False
    var_26 = pick_assets_.pick_assets(count=False, file_path=var_25)
    assert var_26 is False
    var_27 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_27 is False
    pick_assets_.pick_assets_menu(file_path=var_12)


@pytest.mark.xfail(strict=True)
def test_49():
    var_0 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=-221.43)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=1852.46)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=var_2)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=1852.46)
    assert var_6 is False
    var_7 = bool
    var_8 = pick_assets_.pick_assets(count=var_7)
    assert var_8 is False
    var_9 = str
    var_10 = pick_assets_.pick_assets(count=var_9)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=-221.43)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(count=-221.43)
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=1852.46)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=var_13)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(count=False, file_path=var_16)
    assert var_17 is False
    var_18 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_18 is False
    var_19 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_19 is False
    var_20 = pick_assets_.pick_assets(count=False, file_path=var_19)
    assert var_20 is False
    var_21 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_21 is False
    var_22 = pick_assets_.pick_assets(count={-311}, location=var_20, file_path=var_19)
    assert var_22 is False
    var_23 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_23 is False
    pick_assets_.pick_assets_menu()


def test_50():
    var_0 = pick_assets_.pick_assets(count=1852.46)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=-221.43)
    assert var_1 is False
    var_2 = lambda *args, **kwargs: [561.04]
    var_3 = pick_assets_.pick_assets(count=var_2)
    assert var_3 is False


def test_51():
    var_0 = pick_assets_.pick_assets(count=1852.46)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=var_1)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=-221.43)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=var_3, location=var_0)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=False, file_path=var_5)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=-221.43)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=var_7)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=False, file_path=var_9)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(
        count=b"\x1c\x8b\xca\xf3\xd3\xe4",
        file_path=b"r\xca-^A\x92D\xeaizs\x1b\x12\xf1\xd9\xc7",
    )
    assert var_12 is False
    var_13 = pick_assets_.pick_assets
    var_14 = pick_assets_.pick_assets(count=[], file_path=var_13)
    assert var_14 is False


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=-221.43)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=1852.46)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=var_2)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=False, file_path=var_5)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=False, file_path=var_7)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count={-311}, location=var_8, file_path=var_7)
    assert var_10 is False
    pick_assets_.pick_assets_menu()


@pytest.mark.xfail(strict=True)
def test_53():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=var_0)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(
        count=b"\x1c\x8b\xca\xf3\xd3\xe4",
        file_path=b"r\xca-^A\x92D\xeaizs\x1b\x12\xf1\xd9\xc7",
    )
    assert var_3 is False
    pick_assets_.pick_assets_menu(file_path=var_2)


@pytest.mark.xfail(strict=True)
def test_54():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=var_0)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count={-311}, location=var_1, file_path=var_0)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=-221.43)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=(), file_path=3981.66)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=-221.43)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=1852.46)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=var_7)
    assert var_9 is False
    pick_assets_.pick_assets_menu()


@pytest.mark.xfail(strict=True)
def test_55():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=var_0)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count={-311}, location=var_1, file_path=var_0)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=-221.43)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=1852.46)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=var_6)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=1852.46)
    assert var_10 is False
    var_11 = bool
    var_12 = pick_assets_.pick_assets(count=var_11)
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(count=-221.43)
    assert var_13 is False
    pick_assets_.pick_assets_menu(file_path=2547)


@pytest.mark.xfail(strict=True)
def test_56():
    var_0 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=-221.43)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=1852.46)
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=var_2)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=1852.46)
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=False, file_path=var_6)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count={-311}, location=var_7, file_path=var_6)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=1852.46)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_11 is False
    var_12 = pick_assets_.pick_assets(count=False, file_path=var_11)
    assert var_12 is False
    var_13 = pick_assets_.pick_assets(count=-221.43)
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=var_13, location=var_10)
    assert var_14 is False
    var_15 = str
    var_16 = pick_assets_.pick_assets(count=var_15)
    assert var_16 is False
    pick_assets_.pick_assets_menu()


def test_57():
    var_0 = pick_assets_.pick_assets(count=-221.43)
    assert var_0 is False
    var_1 = pick_assets_.pick_assets(count=-221.43)
    assert var_1 is False
    var_2 = pick_assets_.pick_assets(count=var_1)
    assert var_2 is False
    var_3 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_3 is False
    var_4 = pick_assets_.pick_assets(count=(), file_path=3981.66)
    assert var_4 is False
    var_5 = pick_assets_.pick_assets(count=set(), file_path="retired")
    assert var_5 is False
    var_6 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_6 is False
    var_7 = pick_assets_.pick_assets(count=-221.43)
    assert var_7 is False
    var_8 = pick_assets_.pick_assets(count=1852.46)
    assert var_8 is False
    var_9 = pick_assets_.pick_assets(count=var_7)
    assert var_9 is False
    var_10 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_10 is False
    var_11 = pick_assets_.pick_assets(count=1852.46)
    assert var_11 is False
    var_12 = bool
    var_13 = pick_assets_.pick_assets(count=var_12)
    assert var_13 is False
    var_14 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_14 is False
    var_15 = pick_assets_.pick_assets(count=False, file_path=var_14)
    assert var_15 is False
    var_16 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_16 is False
    var_17 = pick_assets_.pick_assets(
        count=b"\x1c\x8b\xca\xf3\xd3\xe4",
        file_path=b"r\xca-^A\x92D\xeaizs\x1b\x12\xf1\xd9\xc7",
    )
    assert var_17 is False
    var_18 = pick_assets_.pick_assets(count=1852.46)
    assert var_18 is False
    var_19 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_19 is False
    var_20 = pick_assets_.pick_assets(count=False, file_path=var_19)
    assert var_20 is False
    var_21 = pick_assets_.pick_assets(count=False, file_path=2352.19)
    assert var_21 is False
    var_22 = pick_assets_.pick_assets(count={-311}, location=var_20, file_path=var_19)
    assert var_22 is False
    var_23 = pick_assets_.pick_assets(count=var_12)
    assert var_23 is False
