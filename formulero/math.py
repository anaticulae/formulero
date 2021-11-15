# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2020-2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import re

import configo
import iamraw
import pdfminer.layout
import rawmaker.converter.basic
import utila

FORMULAS_ELEMENTS_MIN = configo.HV_INT_PLUS(default=20)

GROUPBY_XDIFF_DIFF_MAX = configo.HV_FLOAT_PLUS(default=150.0)

RENDER_PAGECONTENT_ALPHARATE_MAX = configo.HV_PERCENT_PLUS(default=50)


class MathConverter(rawmaker.converter.basic.FlippedLayoutAnalyzer):

    def __init__(self, layout=None):
        super().__init__(laparams=layout or LAYOUT)
        self.result = []
        self.xdiff_max = 35.0
        if layout == ONELINE:
            self.xdiff_max = 250.0

    def receive_layout(self, ltpage):
        super().receive_layout(ltpage)
        content = []
        for item in ltpage:
            rendered = render_pagecontent(item, pagenumber=ltpage.pageid)
            if not rendered:
                continue
            content.extend(rendered)
        formulas = select_formulas(
            items=content,
            pagenumber=ltpage.pageid,
            xdiff_max=self.xdiff_max,
        )
        if not formulas:
            return
        pageformulas = iamraw.PageContentRawFormula(
            content=formulas,
            page=ltpage.pageid,
        )
        self.result.append(pageformulas)

    def close_document(self) -> iamraw.PageContentRawFormulas:
        # TODO: RENAME THIS METHOD
        result = list(self.result)
        self.result.clear()
        return result


# TODO: VERIFY THIS CONFIG
LAYOUT = pdfminer.layout.LAParams(
    line_overlap=0.3,
    line_margin=0.001,
    word_margin=0.0001,
    char_margin=5.0,
    detect_vertical=True,
)

# TODO: UNITE WITH RAWMAKER?
ONELINE = pdfminer.layout.LAParams(
    boxes_flow=1.0,
    line_overlap=0.3,
    line_margin=0.5,
    # word_margin=0.5,
    # char_margin=100.0,
    detect_vertical=True,
)


def select_formulas(items, pagenumber: int, xdiff_max: float = 35.0):
    clustered = utila.same_line_cluster(
        items,
        max_diff=FORMULAS_ELEMENTS_MIN,
        min_elements=1,
        matcher=lambda x: x[0][3],
    )

    def bounding(cluster):
        bounds = utila.rectangle_max([item[0] for item in cluster])
        return bounds

    # merge single cluster to group them to bigger formula
    merged = utila.intersecting_rectangle_cluster(  # pylint:disable=E1101
        clustered,
        bounding=bounding,
    )
    clustered = [
        item[0] if len(item) == 1 else utila.flatten(item) for item in merged
    ]
    labels = []
    formulas = []
    for cluster in clustered:
        content = cluster[:]
        # sort from left to right by x0
        content = sorted(content, key=lambda x: x[0][0])
        for group in groupby_xdiff(content, xdiff_max=xdiff_max):
            text = ''.join([item[2] for item in group])
            if islabel(text):
                label = create_formula(group, page=pagenumber)
                labels.append(label)
                continue
            if not isformula(text):
                continue
            formula = create_formula(group, page=pagenumber)
            formulas.append(formula)
    result = assign_label(formulas, labels)
    return result


FORMULA_LABEL_DIFF_MAX = configo.HV_FLOAT_PLUS(default=4.0)


def assign_label(formulas, labels):
    if not labels:
        return formulas
    # sort formula top down by y1
    formulas = sorted(formulas, key=lambda x: x.bounding[3])
    labels = sorted(labels, key=lambda x: x.bounding[3])
    for formula in formulas:
        expected = (formula.bounding[1], formula.bounding[3])
        for label in labels:
            current = (label.bounding[1] + label.bounding[3]) / 2
            if not utila.isinside(
                    current,
                    expected[0],
                    expected[1],
                    maxdiff=FORMULA_LABEL_DIFF_MAX,
            ):
                continue
            formula.label = label.raw
            formula.label_bounding = label.bounding
            # do not assign label twice
            labels.remove(label)
            break
    return formulas


def groupby_xdiff(items, xdiff_max: float = GROUPBY_XDIFF_DIFF_MAX):
    """Split chars in a row which are too wide that there can build a
    formula group."""
    if not items:
        return []
    result = [[items[0]]]
    for char in items[1:]:
        before = result[-1][-1][0][2]  # x1
        current = char[0][0]  # x0
        if utila.near(before, current, diff=xdiff_max):
            result[-1].append(char)
        else:
            result.append([char])
    return result


def create_formula(items, page: int = None) -> iamraw.FormulaRaw:
    chars = [
        iamraw.MathChar(bounding=item[0], size=item[1], value=item[2])
        for item in items
    ]
    return iamraw.FormulaRaw(content=chars, page=page)


def render_pagecontent(item, pagenumber):
    """Collect all figures."""
    if not isinstance(item, pdfminer.layout.LTTextContainer):
        # Figure, line, etc.
        return None
    result = []
    lines = item._objs  # pylint:disable=W0212
    if len(lines) > 1:
        # TODO: HANDLE WITH OTHER ANA
        # multiline could not be a formular
        return None
    content = lines[0]
    if len(content) >= 50:
        # TODO: REPLACE THIS BAD SELECTOR
        raw = ''.join([char._text for char in content._objs])  # pylint:disable=W0212
        alpharate = token_alpha_rate(raw)
        if alpharate and alpharate > RENDER_PAGECONTENT_ALPHARATE_MAX:
            # may a list of words
            return None
    # text = content.get_text().strip()
    # whitequote = len([item for item in text if item == ' ']) / len(text)
    for char in content._objs:  # pylint:disable=W0212
        if isinstance(char, pdfminer.layout.LTAnno):
            continue
        location = utila.roundme(tuple(char.bbox))
        text = char._text  # pylint:disable=W0212
        size = utila.roundme(char.size)
        if not text:
            utila.debug(f'empty char: {pagenumber} {location} {size}')
            continue
        if len(text) == 1:
            result.append((location, size, text))
        else:
            # support multiple chars like `fi`
            for single in text:
                # TODO: ADJUST BOUNDING
                result.append((location, size, single))
    return result


NO_FORMULA = r'\([ ]{0,2}\d{1,2}[ ]{0,2}\.[ ]{0,2}\d{1,2}[ ]{0,2}\)'


def isformula(text: str) -> bool:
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
    """
    text = text.strip()
    if no_formula(text):
        return False
    if special_rate(text):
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


SPECIAL_RATE_LENGTH_MIN = configo.HV_INT_PLUS(default=22)

SPECIAL_RATE_ALPHARATE_MIN = configo.HV_PERCENT_PLUS(default=80)


def special_rate(text: str) -> bool:
    """\
    >>> special_rate('d=1−rmaximalzeDistanz.')
    False
    """
    if len(text) < SPECIAL_RATE_LENGTH_MIN:
        return False
    if '=' in text and '−' in text and utila.parse_numbers(text):
        return False
    alpharate = utila.char_rate(text)
    if alpharate > SPECIAL_RATE_ALPHARATE_MIN:
        return True
    return False


def no_formula(text: str) -> bool:
    """\
    >>> no_formula('d=1−rmaximalzeDistanz.')
    False
    >>> no_formula('Fesl (1978) festgestellt werden? ...................... 47')
    True
    """
    if re.match(NO_FORMULA, text):
        return True
    if text.count('.....'):
        return True
    if re.match(r'\([A-Z]\)', text, re.IGNORECASE):
        # (a) (b)
        return True
    return False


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


def token_alpha_rate(text: str) -> float:
    if not text or not text.strip():
        return None
    splitted = text.split()
    alpha = [item for item in splitted if item.isalpha()]
    return len(alpha) / len(splitted)
