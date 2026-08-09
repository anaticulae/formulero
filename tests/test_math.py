# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2020-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import hoverpower
import rawmaker.reader
import serializeraw
import utilo

import formulero.features.text
import tests


@tests.requires(hoverpower.HOME050_PDF)
def test_homework50_page8():
    source = hoverpower.HOME050_PDF
    with rawmaker.reader.read(source) as pdf:
        extracted = formulero.features.text.extract_content(pdf, pages=8)
    formula = utilo.select_content(extracted, page=8)
    assert len(formula) == 3  # VALIDATED


@tests.requires(hoverpower.BACHELOR090_PDF)
def test_dump_and_load_formula(td, mp):  # pylint:disable=W0613
    source = hoverpower.BACHELOR090_PDF
    loaded = tests.text(source, 51, mp=mp, flat=False)
    assert len(loaded) == 1
    dumped = serializeraw.dump_rawformulas(loaded)
    loadafter = serializeraw.load_rawformulas(dumped)
    assert loadafter == loaded


@tests.requires(hoverpower.DISS143_PDF)
def test_label_diss143page27(td, mp):  # pylint:disable=W0613
    source = hoverpower.DISS143_PDF
    loaded = tests.text(source, 27, mp=mp)
    formulas = [formula.raw for formula in loaded]
    assert len(formulas) == 2
    assert '(1.1)' in str(formulas)
    assert '(1.2)' in str(formulas)
