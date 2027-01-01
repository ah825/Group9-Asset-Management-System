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
import src.main

main_ = sys.modules["src.main"]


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
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24


def test_1():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False


def test_2():
    var_0 = main_.run_feature(name=False, file_path={})
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24


def test_3():
    var_0 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24


def test_4():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False
    var_2 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_2 is False
    var_3 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_3 is False
    var_4 = main_.run_feature(name=0)
    assert var_4 is False


def test_5():
    var_0 = main_.run_feature(name=False, file_path={})
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = main_.run_feature(name=var_2)
    assert var_3 is False


def test_6():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False
    var_2 = list
    var_3 = main_.run_feature(name=True, file_path=var_2)
    assert var_3 is False


def test_7():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24


def test_8():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24


def test_9():
    var_0 = main_.run_feature(name=())
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24


def test_10():
    var_0 = main_.run_feature(name=False, file_path={})
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=False, file_path={})
    assert var_1 is False
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_2 is False
    var_3 = main_.run_feature(name=var_2)
    assert var_3 is False
    var_4 = main_.run_feature(name=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_5 is False
    var_6 = main_.run_feature(name=var_5)
    assert var_6 is False
    var_7 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_7 is False
    var_8 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_8 is False
    var_9 = main_.run_feature(name=0)
    assert var_9 is False
    var_10 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_10 is False
    var_11 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_11 is False
    var_12 = main_.run_feature(name=())
    assert var_12 is False
    var_13 = main_.run_feature(name=var_4)
    assert var_13 is False


def test_11():
    var_0 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24


def test_12():
    var_0 = main_.run_feature(name=())
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=False, file_path={})
    assert var_1 is False
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_2 is False
    var_3 = main_.run_feature(name=var_2)
    assert var_3 is False
    var_4 = main_.run_feature(name=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_5 is False
    var_6 = main_.run_feature(name=False)
    assert var_6 is False
    var_7 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_7 is False
    var_8 = main_.run_feature(name=var_7)
    assert var_8 is False
    var_9 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_9 is False
    var_10 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_10 is False
    var_11 = main_.run_feature(name=0)
    assert var_11 is False
    var_12 = main_.run_feature(name=False, file_path={})
    assert var_12 is False
    var_13 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_13 is False
    var_14 = main_.run_feature(name=var_13)
    assert var_14 is False
    var_15 = list
    var_16 = main_.run_feature(name=True, file_path=var_15)
    assert var_16 is False
    var_17 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_17 is False
    var_18 = main_.run_feature(name=var_17)
    assert var_18 is False
    var_19 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_19 is False
    var_20 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_20 is False
    var_21 = main_.run_feature(name=var_15, file_path=set())
    assert var_21 is False


def test_13():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=[])
    assert var_1 is False
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_2 is False
    var_3 = main_.run_feature(name=var_2)
    assert var_3 is False
    var_4 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_4 is False
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_5 is False
    var_6 = main_.run_feature(name=0)
    assert var_6 is False
    var_7 = lambda *args, **kwargs: True
    var_8 = main_.run_feature(name=var_3, file_path=var_7)
    assert var_8 is False


def test_14():
    var_0 = main_.run_feature(name=False, file_path={})
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = main_.run_feature(name=var_2)
    assert var_3 is False
    var_4 = main_.run_feature(name=[])
    assert var_4 is False
    var_5 = main_.run_feature(name=False)
    assert var_5 is False
    var_6 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_6 is False
    var_7 = main_.run_feature(name=var_6)
    assert var_7 is False
    var_8 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_8 is False
    var_9 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_9 is False
    var_10 = main_.run_feature(name=0)
    assert var_10 is False
    var_11 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_11 is False
    var_12 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_12 is False
    var_13 = main_.run_feature(name=True)
    assert var_13 is False


def test_15():
    var_0 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=False, file_path={})
    assert var_1 is False
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_2 is False
    var_3 = main_.run_feature(name=var_2)
    assert var_3 is False
    var_4 = main_.run_feature(name=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_5 is False
    var_6 = main_.run_feature(name=var_5)
    assert var_6 is False
    var_7 = list
    var_8 = main_.run_feature(name=True, file_path=var_7)
    assert var_8 is False
    var_9 = main_.run_feature(name=var_8, file_path=var_8)
    assert var_9 is False


def test_16():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=False)
    assert var_1 is False
    var_2 = main_.run_feature(name=False, file_path={})
    assert var_2 is False
    var_3 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_3 is False
    var_4 = main_.run_feature(name=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(name=var_4)
    assert var_5 is False
    var_6 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_6 is False
    var_7 = main_.run_feature(name=var_6)
    assert var_7 is False
    var_8 = list
    var_9 = main_.run_feature(name=True, file_path=var_8)
    assert var_9 is False
    var_10 = main_.run_feature(name=())
    assert var_10 is False
    var_11 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_11 is False
    var_12 = main_.run_feature(name=var_11)
    assert var_12 is False
    var_13 = main_.run_feature(name=[])
    assert var_13 is False
    var_14 = main_.run_feature(name=False)
    assert var_14 is False
    var_15 = main_.run_feature(name=[])
    assert var_15 is False
    var_16 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_16 is False
    var_17 = main_.run_feature(name=var_16)
    assert var_17 is False
    var_18 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_18 is False
    var_19 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_19 is False
    var_20 = main_.run_feature(name=0)
    assert var_20 is False
    var_21 = lambda *args, **kwargs: True
    var_22 = main_.run_feature(name=var_17, file_path=var_21)
    assert var_22 is False
    var_23 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_23 is False
    var_24 = main_.run_feature(name=False, file_path={})
    assert var_24 is False
    var_25 = main_.run_feature(name=var_2)
    assert var_25 is False


def test_17():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=[])
    assert var_1 is False
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_2 is False
    var_3 = main_.run_feature(name=var_2)
    assert var_3 is False
    var_4 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_4 is False
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_5 is False
    var_6 = main_.run_feature(name=0)
    assert var_6 is False
    var_7 = lambda *args, **kwargs: True
    var_8 = main_.run_feature(name=var_3, file_path=var_7)
    assert var_8 is False
    var_9 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_9 is False
    var_10 = main_.run_feature(name=var_9)
    assert var_10 is False
    var_11 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_11 is False
    var_12 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_12 is False
    var_13 = main_.run_feature(name=0)
    assert var_13 is False
    var_14 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_14 is False
    var_15 = main_.run_feature(name=[])
    assert var_15 is False
    var_16 = main_.run_feature(name=False, file_path={})
    assert var_16 is False
    var_17 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_17 is False
    var_18 = main_.run_feature(name=var_17)
    assert var_18 is False
    var_19 = main_.run_feature(name=False)
    assert var_19 is False
    var_20 = main_.run_feature(
        name=complex(-1372.5304, -80.488), file_path=complex(-312.68, -358.257)
    )
    assert var_20 is False


def test_18():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = main_.run_feature(name=False)
    assert var_3 is False
    var_4 = main_.run_feature(name=[])
    assert var_4 is False
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_5 is False
    var_6 = main_.run_feature(name=var_5)
    assert var_6 is False
    var_7 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_7 is False
    var_8 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_8 is False
    var_9 = main_.run_feature(name=0)
    assert var_9 is False
    var_10 = lambda *args, **kwargs: True
    var_11 = main_.run_feature(name=var_6, file_path=var_10)
    assert var_11 is False
    var_12 = main_.run_feature(name=False, file_path={})
    assert var_12 is False
    var_13 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_13 is False
    var_14 = main_.run_feature(name=var_13)
    assert var_14 is False
    var_15 = main_.run_feature(name=var_14)
    assert var_15 is False
    var_16 = main_.run_feature(name="lyoO<.sdvy")
    assert var_16 is False


def test_19():
    var_0 = main_.run_feature
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False


def test_20():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_5 is False
    var_6 = main_.run_feature(name=())
    assert var_6 is False
    var_7 = main_.run_feature(name=var_1)
    assert var_7 is False


def test_21():
    var_0 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=())
    assert var_1 is False
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_2 is False
    var_3 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_3 is False
    var_4 = main_.run_feature(name=False)
    assert var_4 is False
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_5 is False
    var_6 = main_.run_feature(name=var_5)
    assert var_6 is False
    var_7 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_7 is False
    var_8 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_8 is False
    var_9 = main_.run_feature(name=0)
    assert var_9 is False
    var_10 = main_.run_feature(name=False, file_path={})
    assert var_10 is False
    var_11 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_11 is False
    var_12 = main_.run_feature(name=var_11)
    assert var_12 is False
    var_13 = main_.run_feature(name=var_12)
    assert var_13 is False
    var_14 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_14 is False
    var_15 = main_.run_feature(name=var_14)
    assert var_15 is False
    var_16 = main_.run_feature(name=[])
    assert var_16 is False
    var_17 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_17 is False
    var_18 = main_.run_feature(name=var_17)
    assert var_18 is False
    var_19 = list
    var_20 = main_.run_feature(name=True, file_path=var_19)
    assert var_20 is False
    var_21 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_21 is False
    var_22 = main_.run_feature(name=())
    assert var_22 is False
    var_23 = main_.run_feature(name=var_17)
    assert var_23 is False
    var_24 = main_.run_feature(
        name={"Status": 1, "Total and average value": -373, "lyoO<.sdvy": True},
        file_path=(
            1479,
            ".mXs\\\rC:T7}[1Zh",
            "Sort saved assets by id.total assets.Pick assets for audit.Value by location",
        ),
    )
    assert var_24 is False


def test_22():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = bool
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False


def test_23():
    var_0 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = main_.run_feature(name=[])
    assert var_3 is False
    var_4 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_4 is False
    var_5 = main_.run_feature(name=var_4)
    assert var_5 is False
    var_6 = list
    var_7 = main_.run_feature(name=True, file_path=var_6)
    assert var_7 is False
    var_8 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_8 is False
    var_9 = main_.run_feature(name=())
    assert var_9 is False
    var_10 = main_.run_feature(name=var_4)
    assert var_10 is False
    var_11 = main_.run_feature(name=False)
    assert var_11 is False
    var_12 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_12 is False
    var_13 = main_.run_feature(name=var_12)
    assert var_13 is False
    var_14 = list
    var_15 = main_.run_feature(name=True, file_path=var_14)
    assert var_15 is False
    var_16 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_16 is False
    var_17 = main_.run_feature(name=())
    assert var_17 is False
    var_18 = main_.run_feature(name=False)
    assert var_18 is False
    var_19 = main_.run_feature(name=[])
    assert var_19 is False
    var_20 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_20 is False
    var_21 = main_.run_feature(name=var_20)
    assert var_21 is False
    var_22 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_22 is False
    var_23 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_23 is False
    var_24 = main_.run_feature(name=0)
    assert var_24 is False
    var_25 = lambda *args, **kwargs: True
    var_26 = main_.run_feature(name=var_21, file_path=var_25)
    assert var_26 is False
    var_27 = main_.run_feature(name=False, file_path={})
    assert var_27 is False
    var_28 = main_.run_feature(name=var_15)
    assert var_28 is False


def test_24():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=[])
    assert var_1 is False
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_2 is False
    var_3 = main_.run_feature(name=var_2)
    assert var_3 is False
    var_4 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_4 is False
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_5 is False
    var_6 = main_.run_feature(name=0)
    assert var_6 is False
    var_7 = lambda *args, **kwargs: True
    var_8 = main_.run_feature(name=var_3, file_path=var_7)
    assert var_8 is False
    var_9 = main_.run_feature(name=False)
    assert var_9 is False
    var_10 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_10 is False
    var_11 = main_.run_feature(name=())
    assert var_11 is False
    var_12 = main_.run_feature(name=False, file_path={})
    assert var_12 is False
    var_13 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_13 is False
    var_14 = main_.run_feature(name=var_13)
    assert var_14 is False
    var_15 = main_.run_feature(name=var_14)
    assert var_15 is False
    var_16 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_16 is False
    var_17 = main_.run_feature(name=var_16)
    assert var_17 is False
    var_18 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_18 is False
    var_19 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_19 is False
    var_20 = main_.run_feature(name=0)
    assert var_20 is False
    var_21 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_21 is False
    var_22 = main_.run_feature(name=var_5, file_path=var_7)
    assert var_22 is False


def test_25():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_5 is False
    var_6 = main_.run_feature(name=())
    assert var_6 is False
    var_7 = main_.run_feature(name=var_1)
    assert var_7 is False
    var_8 = main_.run_feature(name=False)
    assert var_8 is False
    var_9 = main_.run_feature(name=False, file_path={})
    assert var_9 is False
    var_10 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_10 is False
    var_11 = main_.run_feature(name=var_10)
    assert var_11 is False
    var_12 = main_.run_feature(name=var_11)
    assert var_12 is False
    var_13 = main_.run_feature(name=False)
    assert var_13 is False
    var_14 = main_.run_feature(name=[])
    assert var_14 is False
    var_15 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_15 is False
    var_16 = main_.run_feature(name=var_15)
    assert var_16 is False
    var_17 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_17 is False
    var_18 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_18 is False
    var_19 = main_.run_feature(name=0)
    assert var_19 is False
    var_20 = lambda *args, **kwargs: True
    var_21 = main_.run_feature(name=var_16, file_path=var_20)
    assert var_21 is False
    var_22 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_22 is False
    var_23 = main_.run_feature(name=var_22)
    assert var_23 is False
    var_24 = list
    var_25 = main_.run_feature(name=True, file_path=var_24)
    assert var_25 is False
    var_26 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_26 is False
    var_27 = main_.run_feature(name=var_26)
    assert var_27 is False
    var_28 = main_.run_feature(name=())
    assert var_28 is False
    var_29 = main_.run_feature(name=False, file_path={})
    assert var_29 is False
    var_30 = main_.run_feature(name=var_24, file_path=var_13)
    assert var_30 is False


def test_26():
    var_0 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=[])
    assert var_1 is False
    var_2 = main_.run_feature(name=False)
    assert var_2 is False
    var_3 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_3 is False


def test_27():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_5 is False
    var_6 = main_.run_feature(name=())
    assert var_6 is False
    var_7 = main_.run_feature(name=var_1)
    assert var_7 is False
    var_8 = main_.run_feature(name=var_0)
    assert var_8 is False


def test_28():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_5 is False
    var_6 = main_.run_feature(name=())
    assert var_6 is False
    var_7 = main_.run_feature(name=var_1)
    assert var_7 is False
    var_8 = main_.run_feature(name=var_0)
    assert var_8 is False
    var_9 = main_.run_feature(name=False)
    assert var_9 is False
    var_10 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_10 is False
    var_11 = main_.run_feature(name=False, file_path={})
    assert var_11 is False
    var_12 = main_.run_feature(name=False)
    assert var_12 is False
    var_13 = main_.run_feature(name=[])
    assert var_13 is False
    var_14 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_14 is False
    var_15 = main_.run_feature(name=var_14)
    assert var_15 is False
    var_16 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_16 is False
    var_17 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_17 is False
    var_18 = main_.run_feature(name=0)
    assert var_18 is False
    var_19 = lambda *args, **kwargs: True
    var_20 = main_.run_feature(name=var_15, file_path=var_19)
    assert var_20 is False
    var_21 = main_.run_feature(name=[])
    assert var_21 is False
    var_22 = bool
    var_23 = main_.run_feature(name=var_22)
    assert var_23 is False
    var_24 = main_.run_feature
    var_25 = main_.run_feature(name=var_24)
    assert var_25 is False
    var_26 = main_.run_feature(name=())
    assert var_26 is False
    var_27 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_27 is False
    var_28 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_28 is False
    var_29 = main_.run_feature(name=var_28)
    assert var_29 is False
    var_30 = main_.run_feature(name=[], file_path=var_29)
    assert var_30 is False


def test_29():
    var_0 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=[])
    assert var_1 is False
    var_2 = main_.run_feature(name=False)
    assert var_2 is False
    var_3 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_3 is False
    var_4 = main_.run_feature(name=[])
    assert var_4 is False
    var_5 = bool
    var_6 = main_.run_feature(name=var_5)
    assert var_6 is False
    var_7 = main_.run_feature
    var_8 = main_.run_feature(name=var_7)
    assert var_8 is False
    var_9 = main_.run_feature(name=False, file_path={})
    assert var_9 is False
    var_10 = main_.run_feature(name=False, file_path={})
    assert var_10 is False
    var_11 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_11 is False
    var_12 = main_.run_feature(name=var_11)
    assert var_12 is False
    var_13 = main_.run_feature(name=var_12)
    assert var_13 is False
    var_14 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_14 is False
    var_15 = main_.run_feature(name=var_14)
    assert var_15 is False
    var_16 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_16 is False
    var_17 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_17 is False
    var_18 = main_.run_feature(name=0)
    assert var_18 is False
    var_19 = main_.run_feature(name=())
    assert var_19 is False
    var_20 = main_.run_feature(name=False)
    assert var_20 is False
    var_21 = main_.run_feature(name=[])
    assert var_21 is False
    var_22 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_22 is False
    var_23 = main_.run_feature(name=var_22)
    assert var_23 is False
    var_24 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_24 is False
    var_25 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_25 is False
    var_26 = main_.run_feature(name=0)
    assert var_26 is False
    var_27 = lambda *args, **kwargs: True
    var_28 = main_.run_feature(name=var_23, file_path=var_27)
    assert var_28 is False
    var_29 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_29 is False
    var_30 = main_.run_feature(name=var_29)
    assert var_30 is False
    var_31 = list
    var_32 = main_.run_feature(name=True, file_path=var_31)
    assert var_32 is False
    var_33 = main_.run_feature(name=var_8)
    assert var_33 is False


def test_30():
    var_0 = main_.run_feature(name=())
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=[])
    assert var_1 is False
    var_2 = bool
    var_3 = main_.run_feature(name=var_2)
    assert var_3 is False
    var_4 = main_.run_feature(name=False)
    assert var_4 is False
    var_5 = main_.run_feature(name=[])
    assert var_5 is False
    var_6 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_6 is False
    var_7 = main_.run_feature(name=var_6)
    assert var_7 is False
    var_8 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_8 is False
    var_9 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_9 is False
    var_10 = main_.run_feature(name=0)
    assert var_10 is False
    var_11 = lambda *args, **kwargs: True
    var_12 = main_.run_feature(name=var_7, file_path=var_11)
    assert var_12 is False
    var_13 = main_.run_feature(name=var_4, file_path=set())
    assert var_13 is False


def test_31():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=[])
    assert var_1 is False
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_2 is False
    var_3 = main_.run_feature(name=var_2)
    assert var_3 is False
    var_4 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_4 is False
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_5 is False
    var_6 = main_.run_feature(name=0)
    assert var_6 is False
    var_7 = lambda *args, **kwargs: True
    var_8 = main_.run_feature(name=var_3, file_path=var_7)
    assert var_8 is False
    var_9 = main_.run_feature(name=False, file_path={})
    assert var_9 is False
    var_10 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_10 is False
    var_11 = main_.run_feature(name=var_10)
    assert var_11 is False
    var_12 = main_.run_feature(name=var_11)
    assert var_12 is False
    var_13 = main_.run_feature(name=var_7)
    assert var_13 is False


def test_32():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_5 is False
    var_6 = main_.run_feature(name=())
    assert var_6 is False
    var_7 = main_.run_feature(name=var_1)
    assert var_7 is False
    var_8 = main_.run_feature(name=var_0)
    assert var_8 is False
    var_9 = main_.run_feature(name=False, file_path={})
    assert var_9 is False
    var_10 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_10 is False
    var_11 = main_.run_feature(name=[])
    assert var_11 is False
    var_12 = main_.run_feature(name=False)
    assert var_12 is False
    var_13 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_13 is False
    var_14 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_14 is False
    var_15 = main_.run_feature(name=var_14)
    assert var_15 is False
    var_16 = list
    var_17 = main_.run_feature(name=True, file_path=var_16)
    assert var_17 is False
    var_18 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_18 is False
    var_19 = complex
    var_20 = main_.run_feature(name=var_19)
    assert var_20 is False


def test_33():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_5 is False
    var_6 = main_.run_feature(name=())
    assert var_6 is False
    var_7 = main_.run_feature(name=var_1)
    assert var_7 is False
    var_8 = main_.run_feature(name=var_0)
    assert var_8 is False
    var_9 = main_.run_feature(name=False)
    assert var_9 is False
    var_10 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_10 is False
    var_11 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_11 is False
    var_12 = main_.run_feature(name=var_11)
    assert var_12 is False
    var_13 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_13 is False
    var_14 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_14 is False
    var_15 = main_.run_feature(name=0)
    assert var_15 is False
    var_16 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_16 is False
    var_17 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_17 is False
    var_18 = main_.run_feature(name=-122.68, file_path=var_12)
    assert var_18 is False


def test_34():
    var_0 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=[])
    assert var_1 is False
    var_2 = main_.run_feature(name=False)
    assert var_2 is False
    var_3 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_3 is False
    var_4 = main_.run_feature(name=[])
    assert var_4 is False
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_5 is False
    var_6 = main_.run_feature(name=var_5)
    assert var_6 is False
    var_7 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_7 is False
    var_8 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_8 is False
    var_9 = main_.run_feature(name=0)
    assert var_9 is False
    var_10 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_10 is False
    var_11 = main_.run_feature
    var_12 = main_.run_feature(name=var_11)
    assert var_12 is False
    var_13 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_13 is False
    var_14 = main_.run_feature(name=var_13)
    assert var_14 is False
    var_15 = main_.run_feature(name=False)
    assert var_15 is False
    var_16 = main_.run_feature(name=[])
    assert var_16 is False
    var_17 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_17 is False
    var_18 = main_.run_feature(name=var_17)
    assert var_18 is False
    var_19 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_19 is False
    var_20 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_20 is False
    var_21 = main_.run_feature(name=0)
    assert var_21 is False
    var_22 = lambda *args, **kwargs: True
    var_23 = main_.run_feature(name=var_18, file_path=var_22)
    assert var_23 is False
    var_24 = main_.run_feature(name=False)
    assert var_24 is False
    var_25 = main_.run_feature(name=var_22, file_path=var_22)
    assert var_25 is False


def test_35():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False
    var_2 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_2 is False
    var_3 = main_.run_feature(name=[])
    assert var_3 is False
    var_4 = main_.run_feature(name=False)
    assert var_4 is False
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_5 is False
    var_6 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_6 is False
    var_7 = main_.run_feature(name=var_6)
    assert var_7 is False
    var_8 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_8 is False
    var_9 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_9 is False
    var_10 = main_.run_feature(name=0)
    assert var_10 is False
    var_11 = main_.run_feature(name=())
    assert var_11 is False
    var_12 = main_.run_feature(name=var_4, file_path=var_5)
    assert var_12 is False


def test_36():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_3 is False
    var_4 = main_.run_feature(name=False, file_path={})
    assert var_4 is False
    var_5 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_5 is False
    var_6 = main_.run_feature(name=[])
    assert var_6 is False
    var_7 = main_.run_feature(name=False)
    assert var_7 is False
    var_8 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_8 is False
    var_9 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_9 is False
    var_10 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_10 is False
    var_11 = main_.run_feature(name=var_10)
    assert var_11 is False
    var_12 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_12 is False
    var_13 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_13 is False
    var_14 = main_.run_feature(name=0)
    assert var_14 is False
    var_15 = main_.run_feature(name=False)
    assert var_15 is False


def test_37():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_5 is False
    var_6 = main_.run_feature(name=())
    assert var_6 is False
    var_7 = main_.run_feature(name=var_1)
    assert var_7 is False
    var_8 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_8 is False
    var_9 = main_.run_feature(name=var_3)
    assert var_9 is False


def test_38():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_5 is False
    var_6 = main_.run_feature(name=())
    assert var_6 is False
    var_7 = main_.run_feature(name=var_1)
    assert var_7 is False
    var_8 = main_.run_feature(name=var_0)
    assert var_8 is False
    var_9 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_9 is False
    var_10 = main_.run_feature(name=var_3, file_path=False)
    assert var_10 is False


def test_39():
    var_0 = main_.run_feature(name=())
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_1 is False
    var_2 = main_.run_feature(name=[])
    assert var_2 is False
    var_3 = main_.run_feature(name=False)
    assert var_3 is False
    var_4 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_4 is False
    var_5 = main_.run_feature
    var_6 = main_.run_feature(name=var_5)
    assert var_6 is False
    var_7 = main_.run_feature(name=False)
    assert var_7 is False
    var_8 = main_.run_feature(name=complex(-1287.0, -238.6))
    assert var_8 is False


def test_40():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_5 is False
    var_6 = main_.run_feature(name=())
    assert var_6 is False
    var_7 = main_.run_feature(name=var_1)
    assert var_7 is False
    var_8 = main_.run_feature(name=())
    assert var_8 is False
    var_9 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_9 is False
    var_10 = main_.run_feature(name=[])
    assert var_10 is False
    var_11 = main_.run_feature(name=False)
    assert var_11 is False
    var_12 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_12 is False
    var_13 = main_.run_feature
    var_14 = main_.run_feature(name=var_13)
    assert var_14 is False
    var_15 = main_.run_feature(name=False)
    assert var_15 is False
    var_16 = main_.run_feature(name=complex(-1287.0, -238.6))
    assert var_16 is False
    var_17 = main_.run_feature(name=False, file_path={})
    assert var_17 is False
    var_18 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_18 is False
    var_19 = main_.run_feature(name=var_18)
    assert var_19 is False
    var_20 = main_.run_feature(name=var_19)
    assert var_20 is False
    var_21 = main_.run_feature(name=[], file_path=())
    assert var_21 is False


def test_41():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=False, file_path={})
    assert var_1 is False
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_2 is False
    var_3 = main_.run_feature(name=var_2)
    assert var_3 is False
    var_4 = main_.run_feature(name=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(name=[])
    assert var_5 is False
    var_6 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_6 is False
    var_7 = main_.run_feature(name=var_6)
    assert var_7 is False
    var_8 = list
    var_9 = main_.run_feature(name=True, file_path=var_8)
    assert var_9 is False
    var_10 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_10 is False
    var_11 = main_.run_feature(name=())
    assert var_11 is False
    var_12 = main_.run_feature(name=var_6)
    assert var_12 is False
    var_13 = main_.run_feature(name=[])
    assert var_13 is False
    var_14 = bool
    var_15 = main_.run_feature(name=var_14)
    assert var_15 is False
    var_16 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_16 is False
    var_17 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_17 is False
    var_18 = main_.run_feature(name=var_8, file_path=var_14)
    assert var_18 is False


def test_42():
    var_0 = bytes
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False


def test_43():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False
    var_2 = main_.run_feature
    var_3 = main_.run_feature(name=var_2)
    assert var_3 is False
    var_4 = main_.run_feature(name=False, file_path={})
    assert var_4 is False
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_5 is False
    var_6 = main_.run_feature(name=var_5)
    assert var_6 is False
    var_7 = main_.run_feature(name=var_6)
    assert var_7 is False
    var_8 = main_.run_feature(name=())
    assert var_8 is False
    var_9 = bytes
    var_10 = main_.run_feature(name=var_9)
    assert var_10 is False
    var_11 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_11 is False
    var_12 = main_.run_feature(name=var_11)
    assert var_12 is False
    var_13 = list
    var_14 = main_.run_feature(name=True, file_path=var_13)
    assert var_14 is False
    var_15 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_15 is False
    var_16 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_16 is False
    var_17 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_17 is False
    var_18 = main_.run_feature(name=[])
    assert var_18 is False
    var_19 = main_.run_feature(name=False)
    assert var_19 is False
    var_20 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_20 is False
    var_21 = main_.run_feature(name=[])
    assert var_21 is False
    var_22 = bool
    var_23 = main_.run_feature(name=var_22)
    assert var_23 is False
    var_24 = main_.run_feature(name=var_2)
    assert var_24 is False


def test_44():
    var_0 = main_.run_feature
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False
    var_2 = main_.run_feature(name=False)
    assert var_2 is False
    var_3 = main_.run_feature(name=())
    assert var_3 is False
    var_4 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_4 is False
    var_5 = main_.run_feature(name=[])
    assert var_5 is False
    var_6 = main_.run_feature(name=False)
    assert var_6 is False
    var_7 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_7 is False
    var_8 = main_.run_feature
    var_9 = main_.run_feature(name=var_8)
    assert var_9 is False
    var_10 = main_.run_feature(name=False)
    assert var_10 is False
    var_11 = main_.run_feature(name=complex(-1287.0, -238.6))
    assert var_11 is False
    var_12 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_12 is False
    var_13 = main_.run_feature(name=[])
    assert var_13 is False
    var_14 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_14 is False
    var_15 = main_.run_feature(name=var_14)
    assert var_15 is False
    var_16 = list
    var_17 = main_.run_feature(name=True, file_path=var_16)
    assert var_17 is False
    var_18 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_18 is False
    var_19 = main_.run_feature(name=())
    assert var_19 is False
    var_20 = main_.run_feature(name=var_14)
    assert var_20 is False
    var_21 = main_.run_feature(name=())
    assert var_21 is False
    var_22 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_22 is False
    var_23 = main_.run_feature(name=[])
    assert var_23 is False
    var_24 = main_.run_feature(name=False)
    assert var_24 is False
    var_25 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_25 is False
    var_26 = main_.run_feature(name=var_25, file_path=var_23)
    assert var_26 is False


def test_45():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_2 is False
    var_3 = main_.run_feature(name=var_2)
    assert var_3 is False
    var_4 = tuple
    var_5 = main_.run_feature(name=set(), file_path=var_4)
    assert var_5 is False


def test_46():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = bool
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = main_.run_feature(name=[])
    assert var_3 is False
    var_4 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_4 is False
    var_5 = main_.run_feature(name=var_4)
    assert var_5 is False
    var_6 = list
    var_7 = main_.run_feature(name=True, file_path=var_6)
    assert var_7 is False
    var_8 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_8 is False
    var_9 = main_.run_feature(name=())
    assert var_9 is False
    var_10 = main_.run_feature(name=var_4)
    assert var_10 is False
    var_11 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_11 is False
    var_12 = main_.run_feature(name=[])
    assert var_12 is False
    var_13 = main_.run_feature(name=False)
    assert var_13 is False
    var_14 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_14 is False
    var_15 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_15 is False
    var_16 = main_.run_feature(name=var_15)
    assert var_16 is False
    var_17 = list
    var_18 = main_.run_feature(name=True, file_path=var_17)
    assert var_18 is False
    var_19 = main_.run_feature(name=())
    assert var_19 is False
    var_20 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_20 is False
    var_21 = main_.run_feature(name=[])
    assert var_21 is False
    var_22 = main_.run_feature(name=False)
    assert var_22 is False
    var_23 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_23 is False
    var_24 = main_.run_feature
    var_25 = main_.run_feature(name=var_24)
    assert var_25 is False
    var_26 = main_.run_feature(name=False)
    assert var_26 is False
    var_27 = main_.run_feature(name=complex(-1287.0, -238.6))
    assert var_27 is False
    var_28 = main_.run_feature(name=())
    assert var_28 is False
    var_29 = main_.run_feature(name=var_1)
    assert var_29 is False


def test_47():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_5 is False
    var_6 = main_.run_feature(name=())
    assert var_6 is False
    var_7 = main_.run_feature(name=var_1)
    assert var_7 is False
    var_8 = main_.run_feature(name=False)
    assert var_8 is False
    var_9 = main_.run_feature(name=[])
    assert var_9 is False
    var_10 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_10 is False
    var_11 = main_.run_feature(name=var_10)
    assert var_11 is False
    var_12 = list
    var_13 = main_.run_feature(name=True, file_path=var_12)
    assert var_13 is False
    var_14 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_14 is False
    var_15 = main_.run_feature(name=())
    assert var_15 is False
    var_16 = main_.run_feature(name=var_10)
    assert var_16 is False
    var_17 = main_.run_feature(name=var_9)
    assert var_17 is False
    var_18 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_18 is False
    var_19 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_19 is False
    var_20 = main_.run_feature(name=var_19)
    assert var_20 is False
    var_21 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_21 is False
    var_22 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_22 is False
    var_23 = main_.run_feature(name=0)
    assert var_23 is False
    var_24 = main_.run_feature(name=())
    assert var_24 is False
    var_25 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_25 is False
    var_26 = main_.run_feature(name=[])
    assert var_26 is False
    var_27 = main_.run_feature(name=False)
    assert var_27 is False
    var_28 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_28 is False
    var_29 = main_.run_feature
    var_30 = main_.run_feature(name=var_29)
    assert var_30 is False
    var_31 = main_.run_feature(name=False)
    assert var_31 is False
    var_32 = main_.run_feature(name=complex(-1287.0, -238.6))
    assert var_32 is False
    var_33 = main_.run_feature(name=[])
    assert var_33 is False
    var_34 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_34 is False
    var_35 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_35 is False
    var_36 = main_.run_feature(name=var_35)
    assert var_36 is False
    var_37 = tuple
    var_38 = main_.run_feature(name=set(), file_path=var_37)
    assert var_38 is False
    var_39 = main_.run_feature(name=[])
    assert var_39 is False
    var_40 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_40 is False
    var_41 = main_.run_feature(name=var_40)
    assert var_41 is False
    var_42 = list
    var_43 = main_.run_feature(name=True, file_path=var_42)
    assert var_43 is False
    var_44 = main_.run_feature(name=var_41)
    assert var_44 is False


def test_48():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False
    var_2 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_2 is False
    var_3 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_3 is False
    var_4 = main_.run_feature(name=0)
    assert var_4 is False
    var_5 = main_.run_feature(name=False, file_path={})
    assert var_5 is False
    var_6 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_6 is False
    var_7 = main_.run_feature(name=[])
    assert var_7 is False
    var_8 = abs
    var_9 = main_.run_feature(name=None, file_path=var_8)
    assert var_9 is False


def test_49():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False
    var_2 = main_.run_feature(name=[])
    assert var_2 is False
    var_3 = lambda *args, **kwargs: [
        True,
        "Calculate insurance cost,Value by category,Value by category,Find duplicate assets",
    ]
    var_4 = main_.run_feature(name=var_3)
    assert var_4 is False


def test_50():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=[])
    assert var_1 is False
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_2 is False
    var_3 = main_.run_feature(name=var_2)
    assert var_3 is False
    var_4 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_4 is False
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_5 is False
    var_6 = main_.run_feature(name=0)
    assert var_6 is False
    var_7 = main_.run_feature(name=True, file_path=set())
    assert var_7 is False


def test_51():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_3 is False
    var_4 = main_.run_feature(name=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_5 is False
    var_6 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_6 is False
    var_7 = main_.run_feature(name=0)
    assert var_7 is False
    var_8 = main_.run_feature(name=False, file_path={})
    assert var_8 is False
    var_9 = main_.run_feature(name=())
    assert var_9 is False
    var_10 = main_.run_feature
    var_11 = main_.run_feature(name=var_10)
    assert var_11 is False
    var_12 = main_.run_feature(name=False, file_path={})
    assert var_12 is False
    var_13 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_13 is False
    var_14 = main_.run_feature(name=var_13)
    assert var_14 is False
    var_15 = main_.run_feature(name=var_14)
    assert var_15 is False
    var_16 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_16 is False
    var_17 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc", file_path=var_7
    )
    assert var_17 is False


def test_52():
    var_0 = main_.run_feature(name=-875)
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24


def test_53():
    var_0 = main_.run_feature
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False
    var_2 = main_.run_feature(name=False, file_path={})
    assert var_2 is False
    var_3 = main_.run_feature(name=False)
    assert var_3 is False
    var_4 = main_.run_feature(name=[])
    assert var_4 is False
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_5 is False
    var_6 = main_.run_feature(name=var_5)
    assert var_6 is False
    var_7 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_7 is False
    var_8 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_8 is False
    var_9 = main_.run_feature(name=0)
    assert var_9 is False
    var_10 = lambda *args, **kwargs: True
    var_11 = main_.run_feature(name=var_6, file_path=var_10)
    assert var_11 is False
    var_12 = main_.run_feature(name=[])
    assert var_12 is False
    var_13 = bool
    var_14 = main_.run_feature(name=var_13)
    assert var_14 is False
    var_15 = main_.run_feature(name=False)
    assert var_15 is False
    var_16 = main_.run_feature(name=var_4)
    assert var_16 is False


def test_54():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_3 is False
    var_4 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_4 is False
    var_5 = main_.run_feature(name=0)
    assert var_5 is False
    var_6 = str
    var_7 = main_.run_feature(name=var_6, file_path=-615)
    assert var_7 is False


def test_55():
    var_0 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = main_.run_feature(name=False, file_path={})
    assert var_3 is False
    var_4 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_4 is False
    var_5 = main_.run_feature(name=var_4)
    assert var_5 is False
    var_6 = main_.run_feature(name=var_5)
    assert var_6 is False
    var_7 = main_.run_feature(name=[])
    assert var_7 is False
    var_8 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_8 is False
    var_9 = main_.run_feature(name=var_8)
    assert var_9 is False
    var_10 = list
    var_11 = main_.run_feature(name=True, file_path=var_10)
    assert var_11 is False
    var_12 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_12 is False
    var_13 = main_.run_feature(name=())
    assert var_13 is False
    var_14 = main_.run_feature(name=var_8)
    assert var_14 is False
    var_15 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_15 is False
    var_16 = main_.run_feature(name=var_15)
    assert var_16 is False
    var_17 = list
    var_18 = main_.run_feature(name=True, file_path=var_17)
    assert var_18 is False
    var_19 = main_.run_feature(name=False, file_path={})
    assert var_19 is False
    var_20 = main_.run_feature(name=[])
    assert var_20 is False
    var_21 = bool
    var_22 = main_.run_feature(name=var_21)
    assert var_22 is False
    var_23 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_23 is False
    var_24 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_24 is False
    var_25 = main_.run_feature(name=var_24)
    assert var_25 is False
    var_26 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_26 is False
    var_27 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_27 is False
    var_28 = main_.run_feature(name=0)
    assert var_28 is False
    var_29 = main_.run_feature(name=var_11)
    assert var_29 is False


def test_56():
    var_0 = main_.run_feature
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False
    var_2 = main_.run_feature(name=308.83)
    assert var_2 is False


def test_57():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(name=False)
    assert var_1 is False
    var_2 = main_.run_feature(name=[])
    assert var_2 is False
    var_3 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_3 is False
    var_4 = main_.run_feature(name=var_3)
    assert var_4 is False
    var_5 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_5 is False
    var_6 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_6 is False
    var_7 = main_.run_feature(name=0)
    assert var_7 is False
    var_8 = lambda *args, **kwargs: True
    var_9 = main_.run_feature(name=var_4, file_path=var_8)
    assert var_9 is False
    var_10 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_10 is False
    var_11 = main_.run_feature(name=False)
    assert var_11 is False
    var_12 = main_.run_feature(name=False, file_path={})
    assert var_12 is False
    var_13 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_13 is False
    var_14 = main_.run_feature(name=())
    assert var_14 is False
    var_15 = main_.run_feature(name=[])
    assert var_15 is False
    var_16 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_16 is False
    var_17 = main_.run_feature(name=var_16)
    assert var_17 is False
    var_18 = list
    var_19 = main_.run_feature(name=True, file_path=var_18)
    assert var_19 is False
    var_20 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_20 is False
    var_21 = main_.run_feature(name=())
    assert var_21 is False
    var_22 = main_.run_feature(name=var_16)
    assert var_22 is False
    var_23 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_23 is False
    var_24 = main_.run_feature(name=[])
    assert var_24 is False
    var_25 = main_.run_feature(name=False)
    assert var_25 is False
    var_26 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_26 is False
    var_27 = main_.run_feature(name=var_12)
    assert var_27 is False


def test_58():
    var_0 = main_.run_feature(name=False, file_path={})
    assert var_0 is False
    assert isinstance(main_.FEATURES, dict)
    assert len(main_.FEATURES) == 24
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    var_3 = main_.run_feature(name=var_2)
    assert var_3 is False
    var_4 = main_.run_feature(name=())
    assert var_4 is False
    var_5 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_5 is False
    var_6 = main_.run_feature(name=[])
    assert var_6 is False
    var_7 = main_.run_feature(name=False)
    assert var_7 is False
    var_8 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_8 is False
    var_9 = main_.run_feature
    var_10 = main_.run_feature(name=var_9)
    assert var_10 is False
    var_11 = main_.run_feature(name=False)
    assert var_11 is False
    var_12 = main_.run_feature(name=complex(-1287.0, -238.6))
    assert var_12 is False
    var_13 = main_.run_feature(name=False)
    assert var_13 is False
    var_14 = bytes
    var_15 = main_.run_feature(name=var_14, file_path=var_14)
    assert var_15 is False
