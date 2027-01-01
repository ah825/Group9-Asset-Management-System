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


def test_1():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    main_.run_feature(name=var_0)


def test_2():
    var_0 = main_.run_feature(name=False, file_path={})
    assert var_0 is False


def test_3():
    var_0 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_0 is False


def test_4():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    main_.run_feature(name=var_0)
    var_2 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_2 is False
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)


def test_5():
    var_0 = main_.run_feature(name=False, file_path={})
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    main_.run_feature(name=var_2)


def test_6():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    main_.run_feature(name=var_0)
    var_2 = list
    var_3 = main_.run_feature(name=True, file_path=var_2)
    assert var_3 is False


def test_7():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False


def test_8():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False


def test_9():
    var_0 = main_.run_feature(name=())
    assert var_0 is False


def test_10():
    var_0 = main_.run_feature(name=False, file_path={})
    assert var_0 is False
    main_.run_feature(name=False, file_path={})
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_2 is False
    var_3 = main_.run_feature(name=var_2)
    var_4 = main_.run_feature(name=var_3)
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_5)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=())
    main_.run_feature(name=var_4)


def test_11():
    var_0 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_0 is False


def test_12():
    var_0 = main_.run_feature(name=())
    assert var_0 is False
    var_1 = main_.run_feature(name=False, file_path={})
    assert var_1 is False
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_3 = main_.run_feature(name=var_2)
    main_.run_feature(name=var_3)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=False)
    var_7 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_7)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    main_.run_feature(name=False, file_path={})
    var_13 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_13)
    var_15 = list
    main_.run_feature(name=True, file_path=var_15)
    var_17 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_17)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=var_15, file_path=set())


def test_13():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False
    main_.run_feature(name=[])
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_3 = main_.run_feature(name=var_2)
    var_4 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_4 is False
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    var_7 = lambda *args, **kwargs: True
    main_.run_feature(name=var_3, file_path=var_7)


def test_14():
    var_0 = main_.run_feature(name=False, file_path={})
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    main_.run_feature(name=var_2)
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    var_6 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_6)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=True)


def test_15():
    var_0 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_0 is False
    main_.run_feature(name=False, file_path={})
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_2 is False
    var_3 = main_.run_feature(name=var_2)
    main_.run_feature(name=var_3)
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_5)
    var_7 = list
    var_8 = main_.run_feature(name=True, file_path=var_7)
    main_.run_feature(name=var_8, file_path=var_8)


def test_16():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    main_.run_feature(name=False)
    var_2 = main_.run_feature(name=False, file_path={})
    assert var_2 is False
    var_3 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_4 = main_.run_feature(name=var_3)
    main_.run_feature(name=var_4)
    var_6 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_6)
    var_8 = list
    main_.run_feature(name=True, file_path=var_8)
    main_.run_feature(name=())
    var_11 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_11)
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    main_.run_feature(name=[])
    var_16 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_17 = main_.run_feature(name=var_16)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    var_21 = lambda *args, **kwargs: True
    main_.run_feature(name=var_17, file_path=var_21)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=False, file_path={})
    main_.run_feature(name=var_2)


def test_17():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False
    main_.run_feature(name=[])
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_3 = main_.run_feature(name=var_2)
    var_4 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_4 is False
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    var_7 = lambda *args, **kwargs: True
    main_.run_feature(name=var_3, file_path=var_7)
    var_9 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_9)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=[])
    main_.run_feature(name=False, file_path={})
    var_17 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_17)
    main_.run_feature(name=False)
    main_.run_feature(
        name=complex(-1372.5304, -80.488), file_path=complex(-312.68, -358.257)
    )


def test_18():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_1)
    main_.run_feature(name=False)
    main_.run_feature(name=[])
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_6 = main_.run_feature(name=var_5)
    var_7 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_7 is False
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    var_10 = lambda *args, **kwargs: True
    main_.run_feature(name=var_6, file_path=var_10)
    main_.run_feature(name=False, file_path={})
    var_13 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_14 = main_.run_feature(name=var_13)
    main_.run_feature(name=var_14)
    main_.run_feature(name="lyoO<.sdvy")


def test_19():
    var_0 = main_.run_feature
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False


def test_20():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_1)
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_1)


def test_21():
    var_0 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_0 is False
    var_1 = main_.run_feature(name=())
    assert var_1 is False
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=False)
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_5)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    main_.run_feature(name=False, file_path={})
    var_11 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_12 = main_.run_feature(name=var_11)
    main_.run_feature(name=var_12)
    var_14 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_14)
    main_.run_feature(name=[])
    var_17 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_17)
    var_19 = list
    main_.run_feature(name=True, file_path=var_19)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_17)
    main_.run_feature(
        name={"Status": 1, "Total and average value": -373, "lyoO<.sdvy": True},
        file_path=(
            1479,
            ".mXs\\\rC:T7}[1Zh",
            "Sort saved assets by id.total assets.Pick assets for audit.Value by location",
        ),
    )


def test_22():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    var_1 = bool
    main_.run_feature(name=var_1)


def test_23():
    var_0 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    main_.run_feature(name=var_1)
    main_.run_feature(name=[])
    var_4 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_4)
    var_6 = list
    main_.run_feature(name=True, file_path=var_6)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_4)
    main_.run_feature(name=False)
    var_12 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_12)
    var_14 = list
    var_15 = main_.run_feature(name=True, file_path=var_14)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=())
    main_.run_feature(name=False)
    main_.run_feature(name=[])
    var_20 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_21 = main_.run_feature(name=var_20)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    var_25 = lambda *args, **kwargs: True
    main_.run_feature(name=var_21, file_path=var_25)
    main_.run_feature(name=False, file_path={})
    main_.run_feature(name=var_15)


def test_24():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False
    main_.run_feature(name=[])
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_3 = main_.run_feature(name=var_2)
    var_4 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_4 is False
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=0)
    var_7 = lambda *args, **kwargs: True
    main_.run_feature(name=var_3, file_path=var_7)
    main_.run_feature(name=False)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=False, file_path={})
    var_13 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_14 = main_.run_feature(name=var_13)
    main_.run_feature(name=var_14)
    var_16 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_16)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=var_5, file_path=var_7)


def test_25():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_1)
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_1)
    main_.run_feature(name=False)
    main_.run_feature(name=False, file_path={})
    var_10 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_11 = main_.run_feature(name=var_10)
    main_.run_feature(name=var_11)
    var_13 = main_.run_feature(name=False)
    main_.run_feature(name=[])
    var_15 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_16 = main_.run_feature(name=var_15)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    var_20 = lambda *args, **kwargs: True
    main_.run_feature(name=var_16, file_path=var_20)
    var_22 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_22)
    var_24 = list
    main_.run_feature(name=True, file_path=var_24)
    var_26 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_26)
    main_.run_feature(name=())
    main_.run_feature(name=False, file_path={})
    main_.run_feature(name=var_24, file_path=var_13)


def test_26():
    var_0 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_0 is False
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")


def test_27():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_1)
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_1)
    main_.run_feature(name=var_0)


def test_28():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_1)
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_1)
    main_.run_feature(name=var_0)
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=False, file_path={})
    main_.run_feature(name=False)
    main_.run_feature(name=[])
    var_14 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_15 = main_.run_feature(name=var_14)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    var_19 = lambda *args, **kwargs: True
    main_.run_feature(name=var_15, file_path=var_19)
    main_.run_feature(name=[])
    var_22 = bool
    main_.run_feature(name=var_22)
    var_24 = main_.run_feature
    main_.run_feature(name=var_24)
    main_.run_feature(name=())
    main_.run_feature(name=complex(-1372.5304, -80.488))
    var_28 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_29 = main_.run_feature(name=var_28)
    main_.run_feature(name=[], file_path=var_29)


def test_29():
    var_0 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_0 is False
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=[])
    var_5 = bool
    main_.run_feature(name=var_5)
    var_7 = main_.run_feature
    var_8 = main_.run_feature(name=var_7)
    var_9 = main_.run_feature(name=False, file_path={})
    assert var_9 is False
    main_.run_feature(name=False, file_path={})
    var_11 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_12 = main_.run_feature(name=var_11)
    main_.run_feature(name=var_12)
    var_14 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_14)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    main_.run_feature(name=())
    main_.run_feature(name=False)
    main_.run_feature(name=[])
    var_22 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_23 = main_.run_feature(name=var_22)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    var_27 = lambda *args, **kwargs: True
    main_.run_feature(name=var_23, file_path=var_27)
    var_29 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_29)
    var_31 = list
    main_.run_feature(name=True, file_path=var_31)
    main_.run_feature(name=var_8)


def test_30():
    var_0 = main_.run_feature(name=())
    assert var_0 is False
    main_.run_feature(name=[])
    var_2 = bool
    main_.run_feature(name=var_2)
    var_4 = main_.run_feature(name=False)
    main_.run_feature(name=[])
    var_6 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_7 = main_.run_feature(name=var_6)
    var_8 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_8 is False
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    var_11 = lambda *args, **kwargs: True
    main_.run_feature(name=var_7, file_path=var_11)
    main_.run_feature(name=var_4, file_path=set())


def test_31():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False
    main_.run_feature(name=[])
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_3 = main_.run_feature(name=var_2)
    var_4 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_4 is False
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    var_7 = lambda *args, **kwargs: True
    main_.run_feature(name=var_3, file_path=var_7)
    main_.run_feature(name=False, file_path={})
    var_10 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_11 = main_.run_feature(name=var_10)
    main_.run_feature(name=var_11)
    main_.run_feature(name=var_7)


def test_32():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_1)
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_1)
    main_.run_feature(name=var_0)
    main_.run_feature(name=False, file_path={})
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    var_14 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_14)
    var_16 = list
    main_.run_feature(name=True, file_path=var_16)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    var_19 = complex
    main_.run_feature(name=var_19)


def test_33():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_1)
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_1)
    main_.run_feature(name=var_0)
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    var_11 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_12 = main_.run_feature(name=var_11)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=-122.68, file_path=var_12)


def test_34():
    var_0 = main_.run_feature(name=complex(-1372.5304, -80.488))
    assert var_0 is False
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=[])
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_5)
    var_7 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_7 is False
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    var_11 = main_.run_feature
    main_.run_feature(name=var_11)
    var_13 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_13)
    main_.run_feature(name=False)
    main_.run_feature(name=[])
    var_17 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_18 = main_.run_feature(name=var_17)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    var_22 = lambda *args, **kwargs: True
    main_.run_feature(name=var_18, file_path=var_22)
    main_.run_feature(name=False)
    main_.run_feature(name=var_22, file_path=var_22)


def test_35():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    main_.run_feature(name=var_0)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=[])
    var_4 = main_.run_feature(name=False)
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_6 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_6)
    var_8 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_8 is False
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    main_.run_feature(name=())
    main_.run_feature(name=var_4, file_path=var_5)


def test_36():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False
    var_1 = main_.run_feature
    main_.run_feature(name=var_1)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    var_4 = main_.run_feature(name=False, file_path={})
    assert var_4 is False
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    var_10 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_10)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    main_.run_feature(name=False)


def test_37():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_1)
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_1)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=var_3)


def test_38():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_1)
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_1)
    main_.run_feature(name=var_0)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=var_3, file_path=False)


def test_39():
    var_0 = main_.run_feature(name=())
    assert var_0 is False
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    var_5 = main_.run_feature
    main_.run_feature(name=var_5)
    main_.run_feature(name=False)
    main_.run_feature(name=complex(-1287.0, -238.6))


def test_40():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_1)
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_1)
    main_.run_feature(name=())
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    var_13 = main_.run_feature
    main_.run_feature(name=var_13)
    main_.run_feature(name=False)
    main_.run_feature(name=complex(-1287.0, -238.6))
    main_.run_feature(name=False, file_path={})
    var_18 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_19 = main_.run_feature(name=var_18)
    main_.run_feature(name=var_19)
    main_.run_feature(name=[], file_path=())


def test_41():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    var_1 = main_.run_feature(name=False, file_path={})
    assert var_1 is False
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_3 = main_.run_feature(name=var_2)
    main_.run_feature(name=var_3)
    main_.run_feature(name=[])
    var_6 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_6)
    var_8 = list
    main_.run_feature(name=True, file_path=var_8)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_6)
    main_.run_feature(name=[])
    var_14 = bool
    main_.run_feature(name=var_14)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=var_8, file_path=var_14)


def test_42():
    var_0 = bytes
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False


def test_43():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    main_.run_feature(name=var_0)
    var_2 = main_.run_feature
    main_.run_feature(name=var_2)
    var_4 = main_.run_feature(name=False, file_path={})
    assert var_4 is False
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_6 = main_.run_feature(name=var_5)
    main_.run_feature(name=var_6)
    main_.run_feature(name=())
    var_9 = bytes
    main_.run_feature(name=var_9)
    var_11 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_11)
    var_13 = list
    main_.run_feature(name=True, file_path=var_13)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=[])
    var_22 = bool
    main_.run_feature(name=var_22)
    main_.run_feature(name=var_2)


def test_44():
    var_0 = main_.run_feature
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False
    main_.run_feature(name=False)
    main_.run_feature(name=())
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    var_8 = main_.run_feature
    main_.run_feature(name=var_8)
    main_.run_feature(name=False)
    main_.run_feature(name=complex(-1287.0, -238.6))
    var_12 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_12 is False
    main_.run_feature(name=[])
    var_14 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_14)
    var_16 = list
    main_.run_feature(name=True, file_path=var_16)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_14)
    main_.run_feature(name=())
    main_.run_feature(name=complex(-1372.5304, -80.488))
    var_23 = main_.run_feature(name=[])
    main_.run_feature(name=False)
    var_25 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_25, file_path=var_23)


def test_45():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_2)
    var_4 = tuple
    var_5 = main_.run_feature(name=set(), file_path=var_4)
    assert var_5 is False


def test_46():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    var_1 = bool
    main_.run_feature(name=var_1)
    main_.run_feature(name=[])
    var_4 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_4)
    var_6 = list
    var_7 = main_.run_feature(name=True, file_path=var_6)
    assert var_7 is False
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_4)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    var_15 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_15)
    var_17 = list
    main_.run_feature(name=True, file_path=var_17)
    main_.run_feature(name=())
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    var_24 = main_.run_feature
    main_.run_feature(name=var_24)
    main_.run_feature(name=False)
    main_.run_feature(name=complex(-1287.0, -238.6))
    main_.run_feature(name=())
    main_.run_feature(name=var_1)


def test_47():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_1)
    var_3 = list
    var_4 = main_.run_feature(name=True, file_path=var_3)
    assert var_4 is False
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_1)
    main_.run_feature(name=False)
    var_9 = main_.run_feature(name=[])
    var_10 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_10)
    var_12 = list
    main_.run_feature(name=True, file_path=var_12)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_10)
    main_.run_feature(name=var_9)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    var_19 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_19)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    main_.run_feature(name=())
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    var_29 = main_.run_feature
    main_.run_feature(name=var_29)
    main_.run_feature(name=False)
    main_.run_feature(name=complex(-1287.0, -238.6))
    main_.run_feature(name=[])
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    var_35 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_35)
    var_37 = tuple
    main_.run_feature(name=set(), file_path=var_37)
    main_.run_feature(name=[])
    var_40 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_41 = main_.run_feature(name=var_40)
    var_42 = list
    main_.run_feature(name=True, file_path=var_42)
    main_.run_feature(name=var_41)


def test_48():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    main_.run_feature(name=var_0)
    var_2 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_2 is False
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    main_.run_feature(name=False, file_path={})
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=[])
    var_8 = abs
    main_.run_feature(name=None, file_path=var_8)


def test_49():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    main_.run_feature(name=var_0)
    main_.run_feature(name=[])
    var_3 = lambda *args, **kwargs: [
        True,
        "Calculate insurance cost,Value by category,Value by category,Find duplicate assets",
    ]
    main_.run_feature(name=var_3)


def test_50():
    var_0 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_0 is False
    main_.run_feature(name=[])
    var_2 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_2)
    var_4 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_4 is False
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    main_.run_feature(name=True, file_path=set())


def test_51():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_1)
    var_3 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_3)
    var_5 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_5 is False
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    var_7 = main_.run_feature(name=0)
    main_.run_feature(name=False, file_path={})
    main_.run_feature(name=())
    var_10 = main_.run_feature
    main_.run_feature(name=var_10)
    main_.run_feature(name=False, file_path={})
    var_13 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_14 = main_.run_feature(name=var_13)
    main_.run_feature(name=var_14)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc", file_path=var_7
    )


def test_52():
    var_0 = main_.run_feature(name=-875)
    assert var_0 is False


def test_53():
    var_0 = main_.run_feature
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False
    var_2 = main_.run_feature(name=False, file_path={})
    assert var_2 is False
    main_.run_feature(name=False)
    var_4 = main_.run_feature(name=[])
    var_5 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_6 = main_.run_feature(name=var_5)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    var_10 = lambda *args, **kwargs: True
    main_.run_feature(name=var_6, file_path=var_10)
    main_.run_feature(name=[])
    var_13 = bool
    main_.run_feature(name=var_13)
    main_.run_feature(name=False)
    main_.run_feature(name=var_4)


def test_54():
    var_0 = main_.run_feature(name=False)
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_1)
    var_3 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_3 is False
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    var_6 = str
    main_.run_feature(name=var_6, file_path=-615)


def test_55():
    var_0 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_0 is False
    var_1 = main_.run_feature
    var_2 = main_.run_feature(name=var_1)
    assert var_2 is False
    main_.run_feature(name=False, file_path={})
    var_4 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_5 = main_.run_feature(name=var_4)
    main_.run_feature(name=var_5)
    main_.run_feature(name=[])
    var_8 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_8)
    var_10 = list
    var_11 = main_.run_feature(name=True, file_path=var_10)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_8)
    var_15 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_15)
    var_17 = list
    main_.run_feature(name=True, file_path=var_17)
    main_.run_feature(name=False, file_path={})
    main_.run_feature(name=[])
    var_21 = bool
    main_.run_feature(name=var_21)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    var_24 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_24)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    main_.run_feature(name=var_11)


def test_56():
    var_0 = main_.run_feature
    var_1 = main_.run_feature(name=var_0)
    assert var_1 is False
    main_.run_feature(name=308.83)


def test_57():
    var_0 = main_.run_feature(name=[])
    assert var_0 is False
    main_.run_feature(name=False)
    main_.run_feature(name=[])
    var_3 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    var_4 = main_.run_feature(name=var_3)
    var_5 = main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    assert var_5 is False
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=0)
    var_8 = lambda *args, **kwargs: True
    main_.run_feature(name=var_4, file_path=var_8)
    main_.run_feature(name=-234.59, file_path=b"\x1f2enX\x16")
    main_.run_feature(name=False)
    var_12 = main_.run_feature(name=False, file_path={})
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=())
    main_.run_feature(name=[])
    var_16 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    main_.run_feature(name=var_16)
    var_18 = list
    main_.run_feature(name=True, file_path=var_18)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=())
    main_.run_feature(name=var_16)
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    main_.run_feature(name=var_12)


def test_58():
    var_0 = main_.run_feature(name=False, file_path={})
    assert var_0 is False
    var_1 = main_.run_feature(
        name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc"
    )
    assert var_1 is False
    var_2 = main_.run_feature(name=var_1)
    main_.run_feature(name=var_2)
    main_.run_feature(name=())
    main_.run_feature(name=complex(-1372.5304, -80.488))
    main_.run_feature(name=[])
    main_.run_feature(name=False)
    main_.run_feature(name=b"\xc6\x14\x1c'X\xb2\xfe\xd1\x80\x86\xb9Q\xab\xcd\x17xc")
    var_9 = main_.run_feature
    main_.run_feature(name=var_9)
    main_.run_feature(name=False)
    main_.run_feature(name=complex(-1287.0, -238.6))
    main_.run_feature(name=False)
    var_14 = bytes
    main_.run_feature(name=var_14, file_path=var_14)
