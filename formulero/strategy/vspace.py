# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import pdfminer.layout
import utila

import formulero.config
import formulero.math
import formulero.strategy.cluster


def select_formulas(items, pagenumber: int):
    result = []
    grouped = groupby_vspace(items)
    for group in grouped:
        detected = detect_group(group, pagenumber=pagenumber)
        if not detected:
            continue
        result.extend(detected)
    return result


def detect_group(lines: list, pagenumber: int) -> list:
    result = []
    for line in lines:
        # HACK
        raw = pdfminer.layout.LTTextContainer()
        raw.add(line)
        chars = formulero.math.render_pagecontent(
            item=raw,
            pagenumber=pagenumber,
        )
        formulas = formulero.strategy.cluster.select_formulas(
            chars,
            pagenumber=pagenumber,
        )
        result.append(formulas)
    if not all(result):
        # TODO: USE FAILURE RATE TO IMPROVE DETECTION
        # skip group if some line contains no formula, decrease false
        # positive detection
        return None
    result = utila.flatten(result)
    return result


def groupby_vspace(items, vspace_max: float = 5.0):
    if not items:
        return []
    # TODO: VERIFY LTCHAR?
    before = items
    items = [
        item for item in items if not isinstance(item, (
            pdfminer.layout.LTAnno,
            pdfminer.layout.LTChar,
        ))
    ]
    if not items:
        utila.debug(f'only whitespaces: {before}')
        return []
    # TODO: REPLACE WITH UTILA CODE
    result = [[items[0]]]
    for current in items[1:]:
        before = result[-1][-1]
        vspace = current.bbox[1] - before.bbox[3]
        if vspace > vspace_max:
            result.append([current])
        else:
            result[-1].append(current)
    return result
