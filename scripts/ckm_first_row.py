"""Reproduce the first-row CKM history from PDG review editions.

Use --extract DIRECTORY to print a replacement CSV from local YEAR.pdf files
via pdftotext -layout. The offline calculation uses the committed records.
"""
import argparse
import csv
from decimal import Decimal as D
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

DATA = Path(__file__).resolve().parents[1]/'data'/'ckm_first_row.csv'
YEARS = range(2008, 2027)
PPM = D(10**6)


def extract(year, pdf):
    raw = subprocess.check_output(['pdftotext', '-layout', str(pdf), '-']).decode()
    text = unicodedata.normalize('NFKC', raw).replace('−', '-')
    if 'Ceccucci' not in text or 'CKM' not in text:
        raise ValueError(f'check source identity for {year}')
    url = f'https://pdg.lbl.gov/{year}/reviews/rpp{year}-rev-ckm-matrix.pdf'
    revision = re.search(r'Revised (\w+ \d{4})', text)[1]
    row = dict(edition=year, revision=revision, url=url)

    def locate(key, match):
        if not match:
            raise ValueError(f'{year} missing {key}')
        row[f'p_{key}'] = 1+text.count('\f', 0, match.start())

    for k in ('ud', 'us', 'ub'):
        m = re.search(rf'^ +\|V{k} *\| = \(?([0-9]+\.\d+) ± (0\.\d+).*?\(([0-9.]+)\)', text, re.M)
        locate(k, m)
        if k == 'ub' and '10-3' not in m[0]:
            raise ValueError('check Vub units')
        row['eq_'+k], row[k], row[k+'_err'] = m[3], m[1], m[2]
    m = re.search(r'\|Vud *\|2.*?\|Vus *\|2 .*?\|Vub *\|2\s*=\s*([0-9.]+)\s*±\s*([0-9.]+)', text)
    locate('sum', m)
    row['sum'], row['sum_err'] = m.groups()
    # Resolve the stacked errors in the first row of the global-fit matrix.
    # The upper and lower errors may be printed on different lines.
    fit = re.search(r'^ +0\.974\d+[+ ±]', text, re.M)
    locate('fit', fit)
    block = text[fit.start():].split('VCKM')[0]
    values = re.findall(r'(0\.\d+) *(±|\+) *(0\.\d+)', block)
    if len(values) != 3:
        raise ValueError(f'{year} check fit columns')
    lower = iter(re.findall(r'-(0\.\d+)', block))
    for k, (val, sign, up) in zip(('ud', 'us', 'ub'), values):
        row['fit_'+k] = val
        row['fit_'+k+'_plus'] = up
        row['fit_'+k+'_minus'] = up if sign == '±' else next(lower)
    # First two |Vus| estimates in the kaon discussion. In 2008-09 the
    # semileptonic channel alone supplies the numbered |Vus| equation.
    start = text.index('f+ (0) = 0.')
    channels = list(re.finditer(r'\|Vus *\| = (0\.22\d+)\s*±\s*(0\.\d+)', text[start:]))
    for key, match in zip(('kl3', 'kmu2'), channels[:2]):
        row['p_'+key] = 1+text.count('\f', 0, start+match.start())
        row[key], row[key+'_err'] = match.groups()
    row['sha256'] = sha256(pdf.read_bytes()).hexdigest()
    return row


def read():
    with DATA.open() as stream:
        return {int(row['edition']): row for row in csv.DictReader(stream)}


def squares(row):
    # Direct ub and its error are in thousandths. All fitted values are
    # absolute magnitudes. Fitted inputs do not enter the direct test.
    return (D(row['ud'])**2, D(row['us'])**2, (D(row['ub'])/1000)**2)


def change(first, last):
    return tuple((b-a)*PPM for a, b in zip(squares(first), squares(last)))


def weight(row):
    """Effective weight of the leptonic channel, and rounding bounds."""
    s, l, m = map(D, (row['us'], row['kl3'], row['kmu2']))
    es, el, em = [D(5).scaleb(x.as_tuple().exponent-1) for x in (s, l, m)]
    if not (l+el < s-es and s+es < m-em):
        raise ValueError('need two separated channels bracketing the average')
    return ((s-l)/(m-l), (s-es-l-el)/(m+em-l-el), (s+es-l+el)/(m-em-l+el))


def radiative():
    """Fixed-numerator replay, PDG 2020 Vud,Vus Eq. (66.3) and following text."""
    return tuple(D('.97148')/(1+D(d)) for d in ('.02361', '.02467'))


def report(rows):
    print('edition  published sum (error)  replay    change in ppm by ud, us, ub')
    previous = None
    for year, row in rows.items():
        changes = change(previous, row) if previous is not None else ()
        print(year, row['sum'], row['sum_err'], f"{sum(squares(row)):.10f}",
              *(f'{x:+.4f}' for x in changes))
        previous = row
    a, b = rows[2018], rows[2020]
    print('2018 to 2020, contribution by ud, us, ub (ppm)', *change(a, b))
    old, new = radiative()
    print('Vud values for fixed numerator', old.sqrt(), new.sqrt())
    print('inner correction change (ppm)', (new-old)*PPM)
    print('leptonic weight, rounding endpoints')
    for row in (a, b):
        print(row['edition'], *weight(row))
    u, v = weight(a)[0], weight(b)[0]
    w = (u+v)/2
    inputs = ((1-w)*(D(b['kl3'])-D(a['kl3'])) + w*(D(b['kmu2'])-D(a['kmu2'])))
    mix = (v-u)*sum(D(r['kmu2'])-D(r['kl3']) for r in (a, b))/2
    scale = (D(a['us'])+D(b['us']))*PPM
    print('Vus squared from channels and effective weight (ppm)', inputs*scale, mix*scale)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--extract', type=Path, help='directory containing YEAR.pdf')
    directory = parser.parse_args().extract
    if directory:
        rows = [extract(y, directory/f'{y}.pdf') for y in YEARS]
        writer = csv.DictWriter(sys.stdout, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    else:
        report(read())
