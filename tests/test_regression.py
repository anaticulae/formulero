# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import hoverpower

import tests


@tests.requires(hoverpower.DISS272_PDF)
def test_diss272_formula_load(td, mp):  # pylint:disable=W0613
    """There was a problem in formula raw loader when formula is only
    one char long."""
    # TODO: REMOVE THIS TEST AFTER FIXING FORMULA PARSER
    # TODO: REMOVE UTILA PARSE_TUPLE PATCH LATER
    loaded = tests.text(hoverpower.DISS272_PDF, 201, mp=mp)
    assert len(loaded) > 10
