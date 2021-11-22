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
import serializeraw
import utila

import formulero.features.text
import tests


def test_extract_math_homework50_page8():
    source = power.HOME050_PDF
    with rawmaker.reader.read(source) as pdf:
        extracted = formulero.features.text.extract_content(pdf, pages=8)
    formula = utila.select_content(extracted, page=8)
    assert len(formula) == 3  # VALIDATED


def test_dump_and_load_formula(testdir, monkeypatch):
    source = power.BACHELOR090_PDF
    loaded = tests.text(source, 51, monkeypatch=monkeypatch, flat=False)
    assert len(loaded) == 1
    dumped = serializeraw.dump_rawformulas(loaded)
    loadafter = serializeraw.load_rawformulas(dumped)
    assert loadafter == loaded


def test_label_diss143page27(testdir, monkeypatch):
    source = power.DISS143_PDF
    loaded = tests.text(source, 27, monkeypatch=monkeypatch)
    formulas = [formula.raw for formula in loaded]
    assert len(formulas) == 2
    assert '(1.1)' in str(formulas)
    assert '(1.2)' in str(formulas)
