# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import functools
import os

import hoverpower
import pytest
import serializeraw
import utilo
import utilotest

import formulero
import tests

ARCHIVE = os.path.join(formulero.ROOT, 'tests/expected')
night = utilotest.nightly


# yapf:disable
@pytest.mark.parametrize('source, pages', [
    pytest.param(hoverpower.BACHELOR076_PDF, ':', id='bachelor076', marks=night),
    pytest.param(hoverpower.DISS143_PDF, '27', id='diss143'),
    pytest.param(hoverpower.DISS178_PDF, ':', id='diss178', marks=night),
    pytest.param(hoverpower.HOME050_PDF, '31', id='home50'),
    pytest.param(hoverpower.MASTER031_PDF, '3:26', id='master031'),
    pytest.param(hoverpower.MASTER072_PDF, ':', id='master072'),
    pytest.param(hoverpower.MASTER075_PDF, ':', id='master075', marks=night),
    pytest.param(hoverpower.MASTER116_PDF, ':', id='master116', marks=night),
    pytest.param(hoverpower.MASTER193_PDF, ':', id='master193', marks=night),
    pytest.param(hoverpower.MASTER089_PDF, ':', id='master089', marks=night),
])
# yapf:enable
@utilotest.longrun
def test_validate(source, pages, td, mp):
    tests.requires(source)
    runtimer = Evaluate(
        source,
        pages=pages,
        workdir=td.tmpdir,
        mp=mp,
    )
    runtimer.evaluate()


class Evaluate(utilotest.BaseLiner):

    def __init__(self, source, pages, workdir, mp):
        super().__init__(
            program=functools.partial(tests.run, mp=mp),
            step='',
            pages=pages,
            source=source,
            workdir=workdir,
            archive=ARCHIVE,
            loader=self.load_formulas,
            convert_source=False,
        )

    def load_formulas(self, _):  # pylint:disable=W0613,R0201
        path = self.workdir.join('rawmaker__formula_formula.yaml')
        loaded = serializeraw.load_rawformulas(path)
        flatten = utilo.flatten_content(loaded)
        return flatten

    def raw(self, value):
        result = []
        for formula in value:
            pagenr = str(formula.page).zfill(3)
            result.append(f'{pagenr} {formula.raw}')
        result: str = utilo.NEWLINE.join(result)
        return result
