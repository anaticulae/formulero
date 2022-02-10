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

import utila


def quality(items: list) -> list:
    counted = count(items)
    if not counted:
        return []
    maxed = max(counted)
    if maxed > 10:
        utila.error(f'too many formula max: {maxed} | {counted}')
        return []
    mean = statistics.mean(counted)
    if mean > 5.0:
        utila.error(f'formula mean: {mean} | {counted}')
        return []
    return items


def count(items):
    grouped = collections.defaultdict(list)
    for page in items:
        grouped[page.page].extend(page.content)
    result = [len(content) for content in grouped.values()]
    return result
