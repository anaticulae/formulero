# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import functools
import os

import power
import pytest
import serializeraw
import utila
import utilatest

import formulero
import tests

ARCHIVE = os.path.join(formulero.ROOT, 'tests/expected')


@pytest.mark.parametrize('source, pages', [
    pytest.param(power.DISS143_PDF, '27', id='diss143'),
    pytest.param(power.HOME050_PDF, '31', id='home50'),
])
def test_validate(source, pages, testdir, monkeypatch):

    class Evaluate(utilatest.BaseLiner):

        def __init__(self):
            super().__init__(
                program=functools.partial(tests.run, monkeypatch=monkeypatch),
                step='',
                pages=pages,
                workdir=testdir.tmpdir,
                source=source,
                archive=ARCHIVE,
                loader=self.load_formulas,
                convert_source=False,
            )

        def load_formulas(self, _):  # pylint:disable=W0613,R0201
            path = testdir.tmpdir.join('rawmaker__formula_formula.yaml')
            loaded = serializeraw.load_rawformulas(path)
            flatten = utila.flatten_content(loaded)
            return flatten

        def raw(self, value):
            collected = []
            for formula in value:
                collected.append(formula.raw)
            result = utila.NEWLINE.join(collected)
            return result

    Evaluate().evaluate()
