"""Offline checks for the CKM review extraction and dated counterfactual."""
from decimal import Decimal as D
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import ckm_first_row as ckm


def test_replay_each_direct_row():
    rows = ckm.read()
    assert list(rows) == list(range(2008, 2027))
    for year, row in rows.items():
        assert f'/{year}/reviews/rpp{year}-rev-ckm-matrix.pdf' in row['url']
        assert len(row['sha256']) == 64
        assert sum(ckm.squares(row)).quantize(D('.0001')) == D(row['sum'])
        for key in ('ud', 'us', 'ub', 'sum', 'kl3', 'kmu2'):
            assert D(row[key+'_err']) > 0
            assert 2 <= int(row['p_'+key]) <= 14
        assert int(row['p_fit']) >= int(row['p_sum'])
        assert ckm.squares(row | {'fit_ud': '0'}) == ckm.squares(row)
    assert rows[2018]['p_sum'] == '14' and rows[2019]['p_sum'] == '12'
    assert rows[2019]['eq_ud'] == '12.9'
    assert rows[2026]['fit_ub_minus'] == '0.000083'
    assert rows[2026]['fit_ub_plus'] == '0.000088'


def test_reused_reviews_and_error_change():
    rows = ckm.read()
    for year in range(2008, 2026, 2):
        a, b = rows[year], rows[year+1]
        assert a['revision'] == b['revision']
        assert all(a[k] == b[k] for k in ('ud', 'us', 'ub', 'sum', 'sum_err'))
    assert rows[2020]['sum'] == rows[2022]['sum']
    assert rows[2020]['sum_err'] != rows[2022]['sum_err']
    assert ckm.change(rows[2024], rows[2026]) == (0, 0, D('.5397'))


def test_fixed_numerator_and_kaon_weights():
    rows = ckm.read()
    assert ckm.change(rows[2018], rows[2020]) == (D('-973.95'), D('89.76'), D('-.9312'))
    for year, square in zip((2018, 2020), ckm.radiative()):
        assert square.sqrt().quantize(D('.00001')) == D(rows[year]['ud'])
    assert ckm.weight(rows[2018])[2] < ckm.weight(rows[2020])[1]
    with pytest.raises(ValueError):
        ckm.weight(rows[2014])  # Displayed kaon channels coincide.
