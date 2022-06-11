# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import iamraw
import pdfinfo.pages
import serializeraw
import utila

import formulero.quality


def work(
    pdf: str,
    xoneline: str,
    xtext: str,
    xvspace: str,
    pages: tuple = None,
) -> str:
    pcount = pagecount(pdf, pages=pages)
    oneline = serializeraw.load_rawformulas(xoneline, pages=pages)
    text = serializeraw.load_rawformulas(xtext, pages=pages)
    vspace = serializeraw.load_rawformulas(xvspace, pages=pages)
    # decider best
    decided = decide(
        oneline,
        text,
        vspace,
    )
    decided = formulero.quality.quality(
        decided,
        pagecount=pcount,
    )
    # dump best
    dumped = serializeraw.dump_rawformulas(decided)
    return dumped


def decide(oneline, text, vspace) -> iamraw.PageContentRawFormulas:
    result = []
    for page, (txt, one, vsp) in utila.sync_pages((text, oneline, vspace)):
        data = txt, one, vsp
        content = bestone(data)
        current = iamraw.PageContentRawFormula(
            page=page,
            content=list(content),
        )
        result.append(current)
    return result


def bestone(items):
    if not items:
        return None
    best, value = -1, None
    for item in items:
        if not item or not item.content:
            continue
        count = len(item.content)
        if count > best:
            best = count
            value = item.content
    return value


def pagecount(pdf: str, pages: tuple) -> int:
    counted = pdfinfo.pages.determine(pdf)
    result = len([
        page for page in utila.rlist(counted)
        if not utila.should_skip(page, pages=pages)
    ])
    return result
