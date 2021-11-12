# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2020-2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import os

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
    tests.run(f'-i {source} --text --pages=51', monkeypatch=monkeypatch)
    # verify
    formula = os.path.join(testdir.tmpdir, 'formulero__text_text.yaml')
    loaded = serializeraw.load_rawformulas(formula)
    assert loaded
    assert len(loaded[0].content) == 1
    dumped = serializeraw.dump_rawformulas(loaded)
    loadafter = serializeraw.load_rawformulas(dumped)
    assert loadafter == loaded


def test_label_diss143page27(testdir, monkeypatch):
    source = power.DISS143_PDF
    tests.run(f'-i {source} --text --pages=27', monkeypatch=monkeypatch)
    # verify
    formula = os.path.join(testdir.tmpdir, 'formulero__text_text.yaml')
    loaded = serializeraw.load_rawformulas(formula)[0].content
    formulas = [formula.raw for formula in loaded]
    assert len(formulas) == 2
    assert '(1.1)' in str(formulas)
    assert '(1.2)' in str(formulas)
