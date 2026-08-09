# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import collections
import statistics

import configos
import utilo

FORMULA_PERPAGE_MAX = configos.HV_INT_PLUS(default=18)

FORMULA_PERPAGE_MEAN = configos.HV_FLOAT_PLUS(default=5.0)

FORMULA_COUNT_MIN = configos.HolyTable(items=(
    (0, 1),
    (5, 5),
    (10, 10),
    (30, 12),
    (100, 15),
    (150, 18),
    (200, 20),
))


def quality(items: list, pagecount: int) -> list:
    counted = count(items)
    if not counted:
        return []
    formula_count_min = FORMULA_COUNT_MIN(pagecount)
    if sum(counted) < formula_count_min:
        utilo.debug(f'too few formulas: {sum(counted)}, skip result')
        return []
    maxed = max(counted)
    if maxed > FORMULA_PERPAGE_MAX:
        utilo.error(f'too many formula max: {maxed} | {counted}')
        return []
    mean = statistics.mean(counted)
    if mean > FORMULA_PERPAGE_MEAN:
        utilo.error(f'formula mean: {mean} | {counted}')
        return []
    if isbad(items):
        return []
    return items


def count(items):
    grouped = collections.defaultdict(list)
    for page in items:
        grouped[page.page].extend(page.content)
    result = [len(content) for content in grouped.values()]
    return result


def isbad(items):
    formulas = utilo.flatten_content(items)
    bads = [item for item in formulas if bad(item.raw)]
    rate = utilo.rate_rel(bads, formulas)
    if rate > 0.5:
        return True
    return False


YEAR = utilo.compiles(r"""\(\d{4}\)""")


def bad(text: str) -> bool:
    """\
    >>> bad('.Luhmann(1971)schreibtdaher:')
    True
    """
    if YEAR.search(text):
        return True
    text = text.lower()
    if 'vgl.' in text:
        return True
    if 'ebd.' in text:
        return True
    if 'z.B.' in text:
        return True
    return False
