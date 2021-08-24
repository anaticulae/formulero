# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2020-2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import rawmaker.reader
import serializeraw

import formulero.features.text
import formulero.text.math


def work(path: str, pages: tuple = None) -> str:
    with rawmaker.reader.read(path) as pdf:
        formulas = formulero.features.text.extract_content(
            pdf,
            pages=pages,
            layout=formulero.text.math.ONELINE,
        )
    dumped = serializeraw.dump_rawformulas(formulas)
    return dumped
