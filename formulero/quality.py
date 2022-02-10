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

import configo
import utila

FORMULA_PERPAGE_MAX = configo.HV_INT_PLUS(default=18)

FORMULA_PERPAGE_MEAN = configo.HV_FLOAT_PLUS(default=5.0)


def quality(items: list) -> list:
    counted = count(items)
    if not counted:
        return []
    maxed = max(counted)
    if maxed > FORMULA_PERPAGE_MAX:
        utila.error(f'too many formula max: {maxed} | {counted}')
        return []
    mean = statistics.mean(counted)
    if mean > FORMULA_PERPAGE_MEAN:
        utila.error(f'formula mean: {mean} | {counted}')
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
    formulas = utila.flatten_content(items)
    bads = [item for item in formulas if bad(item.raw)]
    rate = utila.rate_rel(bads, formulas)
    if rate > 0.5:
        return True
    return False


YEAR = utila.compiles(r"""\(\d{4}\)""")


def bad(text: str) -> bool:
    """\
    >>> bad('.Luhmann(1971)schreibtdaher:')
    True
    """
    if YEAR.search(text):
        return True
    return False
