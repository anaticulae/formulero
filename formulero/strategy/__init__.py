# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import re

import configo
import utila

SPECIAL_RATE_LENGTH_MIN = configo.HV_INT_PLUS(default=18)

SPECIAL_RATE_ALPHARATE_MIN = configo.HV_PERCENT_PLUS(default=80)

NO_FORMULA = r'\([ ]{0,2}\d{1,2}[ ]{0,2}\.[ ]{0,2}\d{1,2}[ ]{0,2}\)'


def isformula(text: str, length_max: int = 100) -> bool:
    """\
    >>> isformula('Samples sind und ∆t die Samplingperiode')
    False
    >>> isformula('A^2+B^2 = C^')
    True
    >>> isformula('(3 .5 )')
    False
    >>> isformula('(a)')
    False
    >>> isformula('d=1maximalzeDistanz')
    True
    >>> isformula('d=1−rmaximalzeDistanz.')
    True
    >>> isformula('+41;1[3;0+1;2][0;3+2;1')
    True
    >>> isformula('Makulaorgan(Sacculus)')
    False
    >>> isformula('5.3.1 DerZustandsakkusativ(عﻠمٱلكﻼم):')
    False
    """
    text = text.strip().lower()
    if len(text) > length_max:
        return False
    if no_formula(text):
        return False
    if special_rate(text):
        return False
    if special_token(text):
        return False
    if math_character(text):
        return True
    return False


LABEL = utila.compiles(r"""
    \(
        (
            GL\.\d{1,2}|
            \d{1,2}\.\d{1,2}
        )
    \)
""")
LABEL_ATEND = utila.compiles(f'({LABEL.pattern})' + '$')

LABEL_SIMPLE = utila.compiles(r"""
    \d{1,2}[ ]?\-[ ]?\d{1,3}
""")


def islabel(text: str) -> bool:
    """\
    >>> islabel(' (1.45)')
    True
    >>> islabel('(GL.1)')
    True
    >>> islabel('10-23')
    True
    """
    text = text.strip()
    if LABEL.match(text):
        return True
    if LABEL_SIMPLE.match(text):
        return True
    return False


VALUE_ASSIGNMENT = utila.compiles(r'\b[a-z]\=\d')

# "Unicode set for Arabic Unicode Character Range"
# _ranges = [(0x0600, 0x061b), (0x061e, 0x06ff), (0x0700, 0x077f),]
ARABIC = ''.join(chr(item) for item in utila.ranged_list(0x0600, 0x077f))


def special_rate(text: str) -> bool:
    """\
    >>> special_rate('d=1−rmaximalzeDistanz.')
    False
    """
    if '=' in text and '−' in text and utila.parse_numbers(text):
        return False
    if len(text) < SPECIAL_RATE_LENGTH_MIN:
        return False
    if VALUE_ASSIGNMENT.search(text):
        return False
    alpharate = utila.char_rate(text, special=ARABIC)
    if alpharate > SPECIAL_RATE_ALPHARATE_MIN:
        return True
    return False


def special_token(text: str) -> bool:  # pylint:disable=R0911
    """\
    >>> special_token('heute/mitgliederzahlen(abrufdatum29.03.2017)')
    True
    >>> special_token('S.21-31')
    True
    """
    if 'abruf' in text:
        return True
    if 'www' in text:
        return True
    if '.htm' in text:
        return True
    if any(char in text for char in '„“'):
        return True
    if text.count('/') >= 5:
        return True
    if re.search(r's\.[ ]{0,2}\d{1,3}', text, re.IGNORECASE):
        # pagenumber
        return True
    if re.search(r'\d\.\d\.\d', text):
        # 5.2.5
        return True
    return False


def no_formula(text: str) -> bool:  # pylint:disable=R0911
    """\
    >>> no_formula('d=1−rmaximalzeDistanz.')
    False
    >>> no_formula('Fesl (1978) festgestellt werden? ...................... 47')
    True
    >>> no_formula('clear(Izard,2010;Russell,2003).')
    True
    >>> no_formula('Zajonc, 1965')
    True
    """
    if re.match(NO_FORMULA, text):
        return True
    if text.count('.....'):
        return True
    if re.match(r'\([A-Z]\)', text, re.IGNORECASE):
        # (a) (b)
        return True
    years = [year for year in utila.parse_numbers(text) if 1950 < year < 2030]
    if len(years) >= 2:
        return True
    if AUTHOR_YEAR.search(text):
        return True
    if AUTHOR.search(text):
        return True
    return False


AUTHOR_YEAR = utila.compiles(r'[A-Z]{4,12}[ ]{0,2}\,[ ]{0,2}\d{2,4}')
AUTHOR = utila.compiles(r'et[ ]al\.')


def math_character(text: str) -> bool:  # pylint:disable=too-many-return-statements
    if '=' in text:
        return True
    if '(' in text and ')' in text:
        return True
    if '·' in text:
        return True
    if '∆' in text:
        return True
    if '≤' in text:
        return True
    if text.count('+') >= 2:
        # do not detect + list as formula
        return True
    return False
