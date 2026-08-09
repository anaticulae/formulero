# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import hoverpower
import rawmaker.reader
import utilo

import formulero.config
import formulero.features.text
import formulero.math
import formulero.strategy.vspace
import tests


@tests.requires(hoverpower.MASTER116_PDF)
def test_master116page22():
    with rawmaker.reader.read(hoverpower.MASTER116_PDF) as pdf:
        formulas = formulero.features.text.extract_content(
            pdf,
            pages=(22,),
            layout=formulero.config.VSPACE,
            merge_strategy=formulero.strategy.vspace.select_formulas,
            layout_resolve=formulero.math.render_noconvert,
        )
    formulas = utilo.flatten_content(formulas)
    assert len(formulas) == 4
