import math
import random
import string

def check_validation(asset):
    fields = {'asset_id', 'name', 'category', 'value', 'status', 'location'}
    valid = isinstance(asset, dict) and fields.issubset(asset) and (type(asset['asset_id']) is int) and (asset['asset_id'] > 0) and (type(asset['value']) in (int, float)) and math.isfinite(asset['value']) and (asset['value'] >= 0) and all((isinstance(asset[field], str) and bool(asset[field].strip()) for field in ('name', 'category', 'status', 'location')))
    expected = (True, None) if valid else (False, 'Invalid asset input')
    result = storage_.validate_asset(asset)
    assert result == expected
    return result
import sys
import src.storage
storage_ = sys.modules['src.storage']

def test_0():
    check_validation(asset={'value': True, 'status': 0})

def test_1():
    check_validation(asset={'value': True, 'status': 0})
    var_1 = list
    check_validation(asset=var_1)

def test_2():
    var_0 = check_validation(asset={'value': True, 'status': 0})
    check_validation(asset=var_0)

def test_4():
    check_validation(asset=b'\xd5\xfb\x1d\t\x9b\x051\xf6\xf8/\xb7\x1f')

def test_7():
    check_validation(asset=b'\xd5\xfb\x1d\t\x9b\x051\xf6\xf8/\xb7\x1f')
    check_validation(asset={'value': True, 'status': 0})

def test_8():
    check_validation(asset={'value': True, 'status': 0})
    var_1 = lambda *args, **kwargs: []
    check_validation(asset=var_1)

def test_20():
    check_validation(asset=None)

def test_26():
    check_validation(asset=b'H\xdf\xc1\xac\xe82\x98\x15\t\x12\xcaC')

def test_33():
    check_validation(asset={'value': True, 'status': 0})
    var_2 = list
    check_validation(asset=var_2)

def test_38():
    check_validation(asset=None)
    check_validation(asset={'value': True, 'status': 0})

def test_40():
    check_validation(asset={'value': True, 'status': 0})
    check_validation(asset=complex(-5067.4381314, 168.84634))

def test_43():
    check_validation(asset={'value': True, 'status': 0})
    check_validation(asset=b'H\xdf\xc1\xac\xe82\x98\x15\t\x12\xcaC')

def test_49():
    check_validation(asset=b'H\xdf\xc1\xac\xe82\x98\x15\t\x12\xcaC')
    check_validation(asset={'value': True, 'status': 0})

def test_62():
    check_validation(asset=complex(2388.34, -972.24092))

def test_73():
    check_validation(asset=complex(2388.34, -972.24092))
    check_validation(asset={'value': True, 'status': 0})

def test_81():
    check_validation(asset=())

def test_89():
    check_validation(asset=2972.47)

def test_96():
    check_validation(asset=complex(-3003.3406091, 1957.0))

def test_98():
    check_validation(asset=[])

def test_100():
    check_validation(asset={'value': True, 'status': 0})
    check_validation(asset=complex(-3003.3406091, 1957.0))

def test_105():
    check_validation(asset=[])
    check_validation(asset={'value': True, 'status': 0})

def test_107():
    check_validation(asset=complex(-3003.3406091, 1957.0))
    check_validation(asset={'value': True, 'status': 0})

def test_117():
    check_validation(asset=())
    check_validation(asset={'value': True, 'status': 0})

def test_121():
    check_validation(asset=2972.47)
    check_validation(asset={'value': True, 'status': 0})

def test_145():
    check_validation(asset={'value': True, 'status': 0})
    check_validation(asset=[])

def test_177():
    check_validation(asset=-1999)

def test_190():
    check_validation(asset=b'J\x9f\xb03n\x00\xde\xb5\x9d:g\x9d\xf1')

def test_193():
    check_validation(asset=-1999)
    check_validation(asset={'value': True, 'status': 0})

def test_221():
    var_0 = lambda *args, **kwargs: 'asset_id name name name'
    check_validation(asset=var_0)

def test_222():
    var_0 = lambda *args, **kwargs: '\x0b\x0bx1"xc*jaL}'
    check_validation(asset=var_0)

def test_233():
    var_0 = lambda *args, **kwargs: '\x0b\x0bx1"xc*jaL}'
    check_validation(asset=var_0)
    check_validation(asset={'value': True, 'status': 0})

def test_240():
    check_validation(asset=b'J\x9f\xb03n\x00\xde\xb5\x9d:g\x9d\xf1')
    check_validation(asset={'value': True, 'status': 0})

def test_250():
    var_0 = bool
    check_validation(asset=var_0)

def test_260():
    var_0 = bool
    check_validation(asset=var_0)
    check_validation(asset={'value': True, 'status': 0})

def test_271():
    var_0 = storage_.validate_asset
    check_validation(asset=var_0)

def test_280():
    check_validation(asset={'Invalid asset input': 3604.84, 'Invalid asset input': 'c.0u-e8', 'location': 0})

def test_287():
    check_validation(asset=[1690.86, 'Invalid asset input:status'])

def test_294():
    check_validation(asset=1415.12)

def test_307():
    check_validation(asset=b'F\x0e\xc0\x9b\xa2\x80\x95\xc7\xady\x85')

def test_316():
    check_validation(asset=1415.12)
    check_validation(asset={'value': True, 'status': 0})

def test_330():
    check_validation(asset=[1690.86, 'Invalid asset input:status'])
    check_validation(asset={'value': True, 'status': 0})

def test_344():
    var_0 = object
    check_validation(asset=var_0)

def test_347():
    var_0 = lambda *args, **kwargs: '\x0b\x0bx1"xc*jaL}'
    check_validation(asset=var_0)
    check_validation(asset={'Invalid asset input': 3604.84, 'Invalid asset input': 'c.0u-e8', 'location': 0})

def test_349():
    check_validation(asset=(True,))

def test_352():
    check_validation(asset={'value': True, 'status': 0})
    check_validation(asset=2972.47)

def test_353():
    var_0 = list
    check_validation(asset=var_0)

def test_362():
    check_validation(asset=b'\x94a\xaa\xb5')

def test_366():
    check_validation(asset={-1096.76, True, 'Ia'})

def test_387():
    var_0 = object
    check_validation(asset=var_0)
    check_validation(asset={'value': True, 'status': 0})

def test_389():
    var_0 = lambda *args, **kwargs: [2, 0, 0]
    check_validation(asset=var_0)

def test_393():
    check_validation(asset={-1096.76, True, 'Ia'})
    check_validation(asset={'value': True, 'status': 0})

def test_397():
    var_0 = set
    check_validation(asset=var_0)

def test_411():
    check_validation(asset={'value': -645.04, 'category': 113.03})

def test_415():
    check_validation(asset=set())

def test_418():
    var_0 = storage_.validate_asset
    check_validation(asset=var_0)
    check_validation(asset={'value': True, 'status': 0})

def test_422():
    check_validation(asset=complex(1664.0203272, 1912.4))

def test_424():
    var_0 = list
    check_validation(asset=var_0)
    check_validation(asset={'value': True, 'status': 0})

def test_444():
    check_validation(asset=0)

def test_450():
    check_validation(asset=(0,))

def test_452():
    check_validation(asset=['<x2x|K\x0bnG', True, 1180.38])

def test_456():
    check_validation(asset=b'\x94a\xaa\xb5')
    check_validation(asset={'value': True, 'status': 0})

def test_460():
    var_0 = lambda *args, **kwargs: 'asset_id name name name'
    check_validation(asset=var_0)
    check_validation(asset={'value': True, 'status': 0})

def test_464():
    check_validation(asset=complex(1664.0203272, 1912.4))
    check_validation(asset={'value': True, 'status': 0})

def test_466():
    check_validation(asset=213)

def test_471():
    var_0 = check_validation(asset={'Invalid asset input': 3604.84, 'Invalid asset input': 'c.0u-e8', 'location': 0})
    check_validation(asset=var_0)

def test_472():
    check_validation(asset='jO][Cjhoj/oP')

def test_481():
    var_0 = lambda *args, **kwargs: []
    check_validation(asset=var_0)

def test_486():
    check_validation(asset=b'F\x0e\xc0\x9b\xa2\x80\x95\xc7\xady\x85')
    check_validation(asset={'value': True, 'status': 0})

def test_488():
    var_0 = set
    check_validation(asset=var_0)
    check_validation(asset={'value': True, 'status': 0})

def test_492():
    check_validation(asset=(True,))
    check_validation(asset={'value': True, 'status': 0})

def test_493():
    var_0 = lambda *args, **kwargs: []
    check_validation(asset=var_0)
    check_validation(asset={'value': True, 'status': 0})

def test_495():
    var_0 = lambda *args, **kwargs: [2, 0, 0]
    check_validation(asset=var_0)
    check_validation(asset={'value': True, 'status': 0})

def test_509():
    check_validation(asset={-1096.76, True, 'Ia'})
    check_validation(asset={'Invalid asset input': 3604.84, 'Invalid asset input': 'c.0u-e8', 'location': 0})

def test_529():
    check_validation(asset={"L|.RH`('8&"})

def test_542():
    check_validation(asset={"L|.RH`('8&"})
    check_validation(asset={'value': True, 'status': 0})

def test_545():
    check_validation(asset=['<x2x|K\x0bnG', True, 1180.38])
    check_validation(asset={'value': True, 'status': 0})

def test_548():
    check_validation(asset=complex(-1478.4747, 1655.0))

def test_558():
    check_validation(asset=complex(-1478.4747, 1655.0))
    check_validation(asset={'value': True, 'status': 0})

def test_561():
    check_validation(asset={'Invalid asset input': 3604.84, 'Invalid asset input': 'c.0u-e8', 'location': 0})
    var_1 = bool
    check_validation(asset=var_1)

def test_567():
    check_validation(asset={'category': True, 'status': 306})

def test_572():
    check_validation(asset=b'm\xb3\x03\x1c\x80\x7fG\x8d\xc9')

def test_579():
    check_validation(asset=0)
    check_validation(asset={'value': True, 'status': 0})

def test_591():
    check_validation(asset=(0,))
    check_validation(asset={'value': True, 'status': 0})

def test_621():
    check_validation(asset='9sC')

def test_628():
    check_validation(asset=True)

def test_639():
    check_validation(asset='9sC')
    check_validation(asset={'value': True, 'status': 0})

def test_640():
    check_validation(asset=1281.16)

def test_641():
    check_validation(asset={})

def test_642():
    check_validation(asset=b'$\x89\xd1{L\xd5\x06\x1c\x8f<n\x97\xa1\xd3h\x92\r')

def test_662():
    check_validation(asset=[])
    check_validation(asset={})

def test_687():
    var_0 = abs
    check_validation(asset=var_0)

def test_692():
    check_validation(asset={'value': -645.04, 'category': 113.03})
    var_2 = list
    check_validation(asset=var_2)

def test_697():
    check_validation(asset=b'\xbf \x8b\xb6y\xde')

def test_700():
    var_0 = lambda *args, **kwargs: -533
    check_validation(asset=var_0)

def test_702():
    check_validation(asset=complex(-1352.8, -3515.580898))

def test_705():
    var_1 = check_validation(asset={'value': True, 'status': 0})
    check_validation(asset=var_1)

def test_707():
    check_validation(asset=b'$\x89\xd1{L\xd5\x06\x1c\x8f<n\x97\xa1\xd3h\x92\r')
    check_validation(asset={'value': True, 'status': 0})

def test_711():
    var_0 = lambda *args, **kwargs: 'O'
    check_validation(asset=var_0)

def test_719():
    check_validation(asset=())
    check_validation(asset={'category': True, 'status': 306})

def test_724():
    check_validation(asset='jO][Cjhoj/oP')
    check_validation(asset={'value': True, 'status': 0})

def test_730():
    var_0 = lambda *args, **kwargs: False
    check_validation(asset=var_0)

def test_733():
    check_validation(asset=b'm\xb3\x03\x1c\x80\x7fG\x8d\xc9')
    check_validation(asset={'value': True, 'status': 0})

def test_738():
    check_validation(asset=complex(2476.3135786, 1305.6703))

def test_754():
    check_validation(asset=True)
    check_validation(asset={'value': True, 'status': 0})

def test_759():
    check_validation(asset=complex(-1352.8, -3515.580898))
    check_validation(asset={'value': True, 'status': 0})

def test_772():
    check_validation(asset=complex(2388.34, -972.24092))
    check_validation(asset={'Invalid asset input': 3604.84, 'Invalid asset input': 'c.0u-e8', 'location': 0})

def test_778():
    check_validation(asset=False)

def test_779():
    check_validation(asset=True)
    check_validation(asset={'Invalid asset input': 3604.84, 'Invalid asset input': 'c.0u-e8', 'location': 0})

def test_783():
    check_validation(asset=1459.32)

def test_788():
    var_0 = lambda *args, **kwargs: False
    check_validation(asset=var_0)
    check_validation(asset={'value': True, 'status': 0})

def test_794():
    check_validation(asset={'value': -645.04, 'category': 113.03})
    check_validation(asset=None)

def test_796():
    check_validation(asset=complex(2476.3135786, 1305.6703))
    check_validation(asset={'value': True, 'status': 0})

def test_798():
    check_validation(asset={'value': -645.04, 'category': 113.03})
    check_validation(asset=[])

def test_803():
    check_validation(asset=1281.16)
    check_validation(asset={'value': True, 'status': 0})

def test_805():
    check_validation(asset={'category': True, 'status': 306})
    check_validation(asset=None)

def test_808():
    check_validation(asset=complex(-1448.246, -787.4))

def test_810():
    var_0 = complex
    check_validation(asset=var_0)

def test_817():
    check_validation(asset={'value': True, 'status': 0})
    var_2 = lambda *args, **kwargs: []
    check_validation(asset=var_2)

def test_836():
    check_validation(asset=False)
    check_validation(asset={'value': True, 'status': 0})

def test_841():
    check_validation(asset=complex(-1448.246, -787.4))
    check_validation(asset={'value': True, 'status': 0})

def test_846():
    check_validation(asset={'location': 'value:status'})

def test_847():
    check_validation(asset={'value': 4428.34, 'value': True, 'status': 2})

def test_851():
    var_0 = str
    check_validation(asset=var_0)

def test_856():
    check_validation(asset=False)
    check_validation(asset={'location': 'value:status'})

def test_863():
    check_validation(asset=[])
    check_validation(asset={'category': True, 'status': 306})

def test_885():
    check_validation(asset=798)

def test_892():
    check_validation(asset=b'\xbf \x8b\xb6y\xde')
    check_validation(asset={'value': True, 'status': 0})

def test_894():
    check_validation(asset='\x0c+@Ap@@')

def test_899():
    check_validation(asset={-1096.76, True, 'Ia'})
    check_validation(asset={})

def test_902():
    check_validation(asset=2506)

def test_906():
    check_validation(asset={'category': False, 'name': False, 'category': 'z#j{jsvi3/s'})

def test_912():
    check_validation(asset=b'\xa0\nX\xed\xae')

def test_917():
    check_validation(asset=798)
    check_validation(asset={'value': True, 'status': 0})

def test_927():
    check_validation(asset={'category': False, 'name': False, 'category': 'z#j{jsvi3/s'})
    check_validation(asset=[])

def test_931():
    check_validation(asset=213)
    check_validation(asset={'value': True, 'status': 0})

def test_942():
    var_0 = lambda *args, **kwargs: -533
    check_validation(asset=var_0)
    check_validation(asset={'value': -645.04, 'category': 113.03})

def test_948():
    check_validation(asset={'category': True, 'status': 306})
    var_2 = list
    check_validation(asset=var_2)

def test_953():
    check_validation(asset=complex(1664.0203272, 1912.4))
    check_validation(asset={})

def test_956():
    check_validation(asset=2972.47)
    check_validation(asset={})

def test_969():
    check_validation(asset=b'\xde\xda\xd3ON=\x8e')

def test_971():
    check_validation(asset=-2711.3)

def test_972():
    var_0 = dict
    check_validation(asset=var_0)

def test_981():
    check_validation(asset=complex(1432.005, 1221.35))

def test_984():
    check_validation(asset=1102.88)

def test_992():
    var_0 = lambda *args, **kwargs: True
    check_validation(asset=var_0)

def test_995():
    check_validation(asset=[-1255.24, '9gQ+[IcTTvYM'])

def test_1024():
    check_validation(asset={'value': True, 'status': 0})
    check_validation(asset=None)

def test_1027():
    check_validation(asset='statuslocation')

def test_1046():
    check_validation(asset=(3, True, -3204))

def test_1052():
    check_validation(asset={'H|`:<3S\n?~', -1014})

def test_1064():
    check_validation(asset={'location': False, 'asset_id': -4225.67})

def test_1080():
    check_validation(asset={'Invalid asset input': 3604.84, 'Invalid asset input': 'c.0u-e8', 'location': 0})
    var_1 = lambda *args, **kwargs: False
    check_validation(asset=var_1)

def test_1084():
    check_validation(asset={'Invalid asset input': 3604.84, 'Invalid asset input': 'c.0u-e8', 'location': 0})
    check_validation(asset=complex(-5067.4381314, 168.84634))

def test_1088():
    check_validation(asset=[2828])

def test_1111():
    check_validation(asset=1809)

def test_1113():
    check_validation(asset='status:Invalid asset input:Invalid asset input')

def test_1119():
    var_0 = hash
    check_validation(asset=var_0)

def test_1126():
    var_0 = lambda *args, **kwargs: [2, 0, 0]
    check_validation(asset=var_0)
    check_validation(asset={'Invalid asset input': 3604.84, 'Invalid asset input': 'c.0u-e8', 'location': 0})

def test_1146():
    check_validation(asset={'Invalid asset input': 3604.84, 'Invalid asset input': 'c.0u-e8', 'location': 0})
    check_validation(asset=2972.47)

def test_1165():
    check_validation(asset='')

def test_1182():
    check_validation(asset=-4895)

def test_1191():
    check_validation(asset={'value': -1521.0, 'category': 'rW|4sf_KFz->PFpXjbp', 'location': "k'TasnW"})

def test_1205():
    check_validation(asset={'Invalid asset input': 3604.84, 'Invalid asset input': 'c.0u-e8', 'location': 0})
    check_validation(asset=None)

def test_1208():
    check_validation(asset={'Invalid asset input': 3604.84, 'Invalid asset input': 'c.0u-e8', 'location': 0})
    check_validation(asset=0)

def test_1211():
    check_validation(asset='asset_id:name:category')

def test_1225():
    var_0 = lambda *args, **kwargs: [2, 0, 0]
    check_validation(asset=var_0)
    check_validation(asset={'location': 'categoryasset_idlocation', 'value': 'CPZD(tPb\tH5Q~Y&\n3', 'status': True})

def test_1237():
    check_validation(asset={-4695.86})

def test_1251():
    check_validation(asset={'Invalid asset input': 3604.84, 'Invalid asset input': 'c.0u-e8', 'location': 0})
    check_validation(asset=[])

def test_1253():
    check_validation(asset=1281.16)
    check_validation(asset={})

def test_1257():
    var_0 = complex
    check_validation(asset=var_0)
    check_validation(asset={'value': True, 'status': 0})

def test_1274():
    check_validation(asset=-114)

def test_1279():
    check_validation(asset=set())
    check_validation(asset={'value': -645.04, 'category': 113.03})

def test_1282():
    check_validation(asset={'location': 'value:status'})
    check_validation(asset=complex(-3003.3406091, 1957.0))

def test_1291():
    check_validation(asset={'name': 721.89, 'status': -2418, 'Invalid asset input': False})

def test_1315():
    check_validation(asset='P+#s<')

def test_1316():
    check_validation(asset=-414.54)


