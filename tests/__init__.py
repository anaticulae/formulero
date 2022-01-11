#==============================================================================
# C O P Y R I G H T
#------------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
#==============================================================================

import functools

import serializeraw
import utila
import utilatest

import formulero
import formulero.cli

#pylint: disable=invalid-name
run = functools.partial(
    utilatest.run_command,
    main=formulero.cli.main,
    process=formulero.PROCESS,
    success=True,
)

failure = functools.partial(
    utilatest.run_command,
    main=formulero.cli.main,
    process=formulero.PROCESS,
    success=False,
)


def oneline(source: str, pages: str, monkeypatch, flat: bool = True):
    run(f'-i {source} --pages={pages} --oneline', monkeypatch=monkeypatch)
    result = serializeraw.load_rawformulas('formulero__oneline_oneline.yaml')
    if flat:
        result = utila.flatten_content(result)
    return result


def text(source: str, pages: str, monkeypatch, flat: bool = True):
    run(f'-i {source} --pages={pages} --text', monkeypatch=monkeypatch)
    result = serializeraw.load_rawformulas('formulero__text_text.yaml')
    if flat:
        result = utila.flatten_content(result)
    return result
