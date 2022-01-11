# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2020-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import rawmaker.reader
import serializeraw

import formulero.config
import formulero.features.oneline
import formulero.features.text
import formulero.math
import formulero.strategy
import formulero.strategy.vspace


def work(path: str, pages: tuple = None) -> str:
    with rawmaker.reader.read(path) as pdf:
        formulas = formulero.features.text.extract_content(
            pdf,
            pages=pages,
            layout=formulero.config.VSPACE,
            layout_resolve=formulero.math.render_noconvert,
            merge_strategy=formulero.strategy.vspace.select_formulas,
        )
    formulas = formulero.features.oneline.separate_labels(formulas)
    dumped = serializeraw.dump_rawformulas(formulas)
    return dumped
