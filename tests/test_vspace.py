# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import power
import rawmaker.reader
import utila

import formulero.config
import formulero.features.text
import formulero.math
import formulero.strategy.vspace


def test_master116page22():
    with rawmaker.reader.read(power.MASTER116_PDF) as pdf:
        formulas = formulero.features.text.extract_content(
            pdf,
            pages=(22,),
            layout=formulero.config.VSPACE,
            merge_strategy=formulero.strategy.vspace.select_formulas,
            layout_resolve=formulero.math.render_noconvert,
        )
    formulas = utila.flatten_content(formulas)
    assert len(formulas) == 4
