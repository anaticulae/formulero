# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import power
import serializeraw
import utilatest

import tests


@utilatest.longrun
def test_cli_run(testdir, monkeypatch):
    source = power.HOME050_PDF
    tests.run(f'-i {source}', monkeypatch=monkeypatch)


def test_master116page23(testdir, monkeypatch):
    """Detect four formula groups."""
    source = power.MASTER116_PDF
    tests.run(f'-i {source} --pages=23 --oneline', monkeypatch=monkeypatch)
    loaded = serializeraw.load_rawformulas('formulero__oneline_oneline.yaml')
    instance = loaded[0].content
    assert len(instance) == 4
