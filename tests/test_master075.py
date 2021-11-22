# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2020-2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import power
import rawmaker.reader

import formulero.config
import formulero.features.text


def test_master075_no_math():
    source = power.MASTER075_PDF
    with rawmaker.reader.read(source) as pdf:
        extracted = formulero.features.text.extract_content(
            pdf,
            pages=(3,),
            layout=formulero.config.ONELINE,
        )
    assert not extracted
