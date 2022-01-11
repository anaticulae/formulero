# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2020-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import re

import iamraw
import rawmaker.reader
import serializeraw

import formulero.config
import formulero.features.text
import formulero.strategy


def work(path: str, pages: tuple = None) -> str:
    with rawmaker.reader.read(path) as pdf:
        formulas = formulero.features.text.extract_content(
            pdf,
            pages=pages,
            layout=formulero.config.ONELINE,
        )
    formulas = separate_labels(formulas)
    dumped = serializeraw.dump_rawformulas(formulas)
    return dumped


def separate_labels(formulas: iamraw.PageContentRawFormulas):
    for page in formulas:
        for formula in page.content:
            if formula.label:
                continue
            splitted = re.split(formulero.strategy.LABEL, formula.raw)
            if len(splitted) >= 2:
                formula.content = formula.content[0:len(splitted[0])]
                formula.label = splitted[1]
    return formulas
