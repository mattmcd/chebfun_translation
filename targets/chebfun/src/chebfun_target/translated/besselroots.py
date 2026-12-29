"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/besselroots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def besselroots(v: Any = _UNSET, n: Any = _UNSET) -> Any:
    j = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(n, 0)):
        j = ml.ml_empty()
        return j
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isscalar(n))) or ml.ml_bool(ml.ml_ne(ml.ml_sub(ml.round(n), n), 0)))) or ml.ml_bool(ml.ml_lt(n, 0)))):
        ml.error('CHEBFUN:besselroots:inputN', 'Input N must be a positive integer')
    s = ml.ml_ctranspose(ml.ml_colon(1, n))
    mu = ml.ml_mtimes(4, ml.ml_mpower(v, 2))
    a1 = ml.ml_mrdivide(1, 8)
    a3 = ml.ml_mrdivide(ml.ml_sub(ml.ml_mtimes(7, mu), 31), 384)
    a5 = ml.ml_mrdivide(ml.ml_mtimes(4, ml.ml_add(3779, ml.ml_mtimes(mu, ml.ml_add(ml.ml_neg(982), ml.ml_mtimes(83, mu))))), 61440)
    a7 = ml.ml_mrdivide(ml.ml_mtimes(6, ml.ml_add(ml.ml_neg(6277237), ml.ml_mtimes(mu, ml.ml_add(1585743, ml.ml_mtimes(mu, ml.ml_add(ml.ml_neg(153855), ml.ml_mtimes(6949, mu))))))), 20643840)
    a9 = ml.ml_mrdivide(ml.ml_mtimes(144, ml.ml_add(2092163573, ml.ml_mtimes(mu, ml.ml_add(ml.ml_neg(512062548), ml.ml_mtimes(mu, ml.ml_add(48010494, ml.ml_mtimes(mu, ml.ml_add(ml.ml_neg(2479316), ml.ml_mtimes(70197, mu))))))))), 11890851840)
    a11 = ml.ml_mrdivide(ml.ml_mtimes(720, ml.ml_add(ml.ml_neg(8249725736393), ml.ml_mtimes(mu, ml.ml_add(1982611456181, ml.ml_mtimes(mu, ml.ml_add(ml.ml_neg(179289628602), ml.ml_mtimes(mu, ml.ml_add(8903961290, ml.ml_mtimes(mu, ml.ml_add(ml.ml_neg(287149133), ml.ml_mtimes(5592657, mu))))))))))), 10463949619200)
    a13 = ml.ml_mrdivide(ml.ml_mtimes(576, ml.ml_add(423748443625564327, ml.ml_mtimes(mu, ml.ml_add(ml.ml_neg(100847472093088506), ml.ml_mtimes(mu, ml.ml_add(8929489333108377, ml.ml_mtimes(mu, ml.ml_add(ml.ml_neg(426353946885548), ml.ml_mtimes(mu, ml.ml_add(13172003634537, ml.ml_mtimes(mu, ml.ml_add(ml.ml_neg(291245357370), ml.ml_mtimes(mu, 4148944183))))))))))))), 13059009124761600)
    b = ml.ml_mtimes(ml.ml_mtimes(0.25, ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, v), ml.ml_mtimes(4, s)), 1)), ml.pi)
    j = ml.ml_sub(b, ml.ml_mtimes(ml.ml_sub(mu, 1), ml.polyval(ml.ml_horzcat(a13, 0, a11, 0, a9, 0, a7, 0, a5, 0, a3, 0, a1, 0), ml.ml_rdivide(1, b))))
    if ml.ml_bool(ml.ml_eq(v, 0)):
        j = ml.ml_set_cow(j, ml.ml_vertcat(2.4048255576957728, 5.5200781102863106, 8.6537279129110122, 11.791534439014281, 14.930917708487785, 18.071063967910922, 21.211636629879258, 24.352471530749302, 27.493479132040254, 30.634606468431975, 33.775820213573568, 36.917098353664044, 40.058425764628239, 43.199791713176730, 46.341188371661814, 49.482609897397817, 52.624051841114996, 55.765510755019979, 58.906983926080942, 62.048469190227170), ml.ml_colon(1, 20))
    elif ml.ml_bool((ml.ml_bool(ml.ml_ge(v, ml.ml_neg(1))) and ml.ml_bool(ml.ml_le(v, 5)))):
        C = ml.ml_vertcat(ml.ml_horzcat(2.883975316228, 8.263194332307, 11.493871452173, 14.689036505931, 17.866882871378, 21.034784308088), ml.ml_horzcat(0.767665211539, 4.209200330779, 4.317988625384, 4.387437455306, 4.435717974422, 4.471319438161), ml.ml_horzcat(ml.ml_neg(0.086538804759), ml.ml_neg(0.164644722483), ml.ml_neg(0.130667664397), ml.ml_neg(0.109469595763), ml.ml_neg(0.094492317231), ml.ml_neg(0.083234240394)), ml.ml_horzcat(0.020433979038, 0.039764618826, 0.023009510531, 0.015359574754, 0.011070071951, 0.008388073020), ml.ml_horzcat(ml.ml_neg(0.006103761347), ml.ml_neg(0.011799527177), ml.ml_neg(0.004987164201), ml.ml_neg(0.002655024938), ml.ml_neg(0.001598668225), ml.ml_neg(0.001042443435)), ml.ml_horzcat(0.002046841322, 0.003893555229, 0.001204453026, 0.000511852711, 0.000257620149, 0.000144611721), ml.ml_horzcat(ml.ml_neg(0.000734476579), ml.ml_neg(0.001369989689), ml.ml_neg(0.000310786051), ml.ml_neg(0.000105522473), ml.ml_neg(0.000044416219), ml.ml_neg(0.000021469973)), ml.ml_horzcat(0.000275336751, 0.000503054700, 0.000083834770, 0.000022761626, 0.000008016197, 0.000003337753), ml.ml_horzcat(ml.ml_neg(0.000106375704), ml.ml_neg(0.000190381770), ml.ml_neg(0.000023343325), ml.ml_neg(0.000005071979), ml.ml_neg(0.000001495224), ml.ml_neg(0.000000536428)), ml.ml_horzcat(0.000042003336, 0.000073681222, 0.000006655551, 0.000001158094, 0.000000285903, 0.000000088402), ml.ml_horzcat(ml.ml_neg(0.000016858623), ml.ml_neg(0.000029010830), ml.ml_neg(0.000001932603), ml.ml_neg(0.000000269480), ml.ml_neg(0.000000055734), ml.ml_neg(0.000000014856)), ml.ml_horzcat(0.000006852440, 0.000011579131, 0.000000569367, 0.000000063657, 0.000000011033, 0.000000002536), ml.ml_horzcat(ml.ml_neg(0.000002813300), ml.ml_neg(0.000004672877), ml.ml_neg(0.000000169722), ml.ml_neg(0.000000015222), ml.ml_neg(0.000000002212), ml.ml_neg(0.000000000438)), ml.ml_horzcat(0.000001164419, 0.000001903082, 0.000000051084, 0.000000003677, 0.000000000448, 0.000000000077), ml.ml_horzcat(ml.ml_neg(0.000000485189), ml.ml_neg(0.000000781030), ml.ml_neg(0.000000015501), ml.ml_neg(0.000000000896), ml.ml_neg(0.000000000092), ml.ml_neg(0.000000000014)), ml.ml_horzcat(0.000000203309, 0.000000322648, 0.000000004736, 0.000000000220, 0.000000000019, 0.000000000002), ml.ml_horzcat(ml.ml_neg(0.000000085602), ml.ml_neg(0.000000134047), ml.ml_neg(0.000000001456), ml.ml_neg(0.000000000054), ml.ml_neg(0.000000000004), 0), ml.ml_horzcat(0.000000036192, 0.000000055969, 0.000000000450, 0.000000000013, 0, 0), ml.ml_horzcat(ml.ml_neg(0.000000015357), ml.ml_neg(0.000000023472), ml.ml_neg(0.000000000140), ml.ml_neg(0.000000000003), 0, 0), ml.ml_horzcat(0.000000006537, 0.000000009882, 0.000000000043, 0.000000000001, 0, 0), ml.ml_horzcat(ml.ml_neg(0.000000002791), ml.ml_neg(0.000000004175), ml.ml_neg(0.000000000014), 0, 0, 0), ml.ml_horzcat(0.000000001194, 0.000000001770, 0.000000000004, 0, 0, 0), ml.ml_horzcat(ml.ml_neg(0.000000000512), ml.ml_neg(0.000000000752), 0, 0, 0, 0), ml.ml_horzcat(0.000000000220, 0.000000000321, 0, 0, 0, 0), ml.ml_horzcat(ml.ml_neg(0.000000000095), ml.ml_neg(0.000000000137), 0, 0, 0, 0), ml.ml_horzcat(0.000000000041, 0.000000000059, 0, 0, 0, 0), ml.ml_horzcat(ml.ml_neg(0.000000000018), ml.ml_neg(0.000000000025), 0, 0, 0, 0), ml.ml_horzcat(0.000000000008, 0.000000000011, 0, 0, 0, 0), ml.ml_horzcat(ml.ml_neg(0.000000000003), ml.ml_neg(0.000000000005), 0, 0, 0, 0), ml.ml_horzcat(0.000000000001, 0.000000000002, 0, 0, 0, 0))
        j = ml.ml_set_cow(j, ml.ml_transpose(chebtech.clenshaw(ml.ml_mrdivide(ml.ml_sub(v, 2), 3), C)), ml.ml_colon(1, 6))
        j = ml.ml_set_cow(j, ml.ml_mtimes(ml.ml_get(j, 1), ml.sqrt(ml.ml_add(v, 1))), 1)
    j = ml.ml_get(j, ml.ml_colon(1, n))
    return j
