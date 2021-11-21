# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import configo
import iamraw
import utila

import formulero.strategy

FORMULAS_ELEMENTS_MIN = configo.HV_INT_PLUS(default=20)

GROUPBY_XDIFF_DIFF_MAX = configo.HV_FLOAT_PLUS(default=150.0)

FORMULA_LABEL_DIFF_MAX = configo.HV_FLOAT_PLUS(default=4.0)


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
            if formulero.strategy.islabel(text):
                label = create_formula(group, page=pagenumber)
                labels.append(label)
                continue
            if not formulero.strategy.isformula(text):
                continue
            formula = create_formula(group, page=pagenumber)
            formulas.append(formula)
    result = assign_label(formulas, labels)
    return result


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
