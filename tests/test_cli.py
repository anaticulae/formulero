# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import hoverpower
import utilotest

import tests


@tests.requires(hoverpower.HOME050_PDF)
@utilotest.longrun
def test_cli_run(td, mp):  # pylint:disable=W0613
    source = hoverpower.HOME050_PDF
    tests.run(f'-i {source}', mp=mp)


@tests.requires(hoverpower.MASTER116_PDF)
def test_master116page23(td, mp):  # pylint:disable=W0613
    """Detect four formula groups."""
    source = hoverpower.MASTER116_PDF
    formulas = tests.oneline(source, pages=23, mp=mp)
    assert len(formulas) == 4
