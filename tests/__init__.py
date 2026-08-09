#==============================================================================
# C O P Y R I G H T
#------------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
#==============================================================================

import functools

import pytest
import serializeraw
import utilo
import utilotest

import formulero
import formulero.cli

#pylint: disable=invalid-name
run = functools.partial(
    utilotest.run_command,
    main=formulero.cli.main,
    process=formulero.PROCESS,
    expect=True,
)

failure = functools.partial(
    utilotest.run_command,
    main=formulero.cli.main,
    process=formulero.PROCESS,
    expect=False,
)

requires = lambda x: pytest.mark.skipif(
    not utilo.exists(x),
    reason='download: {x}',
)


def oneline(source: str, pages: str, mp, flat: bool = True):
    run(f'-i {source} --pages={pages} --oneline', mp=mp)
    result = serializeraw.load_rawformulas('formulero__oneline_oneline.yaml')
    if flat:
        result = utilo.flatten_content(result)
    return result


def text(source: str, pages: str, mp, flat: bool = True):
    run(f'-i {source} --pages={pages} --text', mp=mp)
    result = serializeraw.load_rawformulas('formulero__text_text.yaml')
    if flat:
        result = utilo.flatten_content(result)
    return result
