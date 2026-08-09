# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2020-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import hoverpower
import pytest
import rawmaker.reader
import serializeraw
import utilo

import formulero.features.text
import tests


@tests.requires(hoverpower.MASTER110_PDF)
def test_master110_page28_48():
    source = hoverpower.MASTER110_PDF
    with rawmaker.reader.read(source) as pdf:
        extracted = formulero.features.text.extract_content(pdf, pages=(28, 48))
    page28 = utilo.select_content(extracted, page=28)
    assert len(page28) == 1
    page48 = utilo.select_content(extracted, page=48)
    assert len(page48) == 4  # NOT VALIDATED


@tests.requires(hoverpower.MASTER110_PDF)
def test_master110_page29():
    source = hoverpower.MASTER110_PDF
    with rawmaker.reader.read(source) as pdf:
        extracted = formulero.features.text.extract_content(pdf, pages=29)
    page29 = utilo.select_content(extracted, page=29)
    assert len(page29) == 2
    assert page29[0].page == 29
    assert page29[1].page == 29


@tests.requires(hoverpower.MASTER110_PDF)
def test_master110_page62_83():
    """Ensure to handle empty characters correctly.

    HINT: Don't know why empty characters are generated.
    """
    source = hoverpower.MASTER110_PDF
    with rawmaker.reader.read(source) as pdf:
        extracted = formulero.features.text.extract_content(pdf, pages=(62, 83))
    dumped = serializeraw.dump_rawformulas(extracted)
    # ensure that loading works correctly
    loaded = serializeraw.load_rawformulas(dumped)
    assert loaded == extracted, 'investigate iamraw/serializeraw converter'


@tests.requires(hoverpower.MASTER110_PDF)
def test_master110_page67():
    source = hoverpower.MASTER110_PDF
    with rawmaker.reader.read(source) as pdf:
        extracted = formulero.features.text.extract_content(pdf, pages=67)

    formulas = extracted[0].content
    assert len(formulas) == 3


@pytest.mark.xfail(reason='improve math parser')
@tests.requires(hoverpower.MASTER110_PDF)
def test_master110_page59():
    source = hoverpower.MASTER110_PDF
    with rawmaker.reader.read(source) as pdf:
        extracted = formulero.features.text.extract_content(pdf, pages=59)
    formulas = extracted[0].content
    assert len(formulas) == 10  # VALIDATED
