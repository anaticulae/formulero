# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import iamraw
import serializeraw
import utila


def work(textx: str, oneliner: str, pages: tuple = None) -> str:
    text = serializeraw.load_rawformulas(textx, pages=pages)
    oneline = serializeraw.load_rawformulas(oneliner, pages=pages)
    # decider best
    decided = decide(text, oneline)
    # dump best
    dumped = serializeraw.dump_rawformulas(decided)
    return dumped


def decide(text, oneline) -> iamraw.PageContentRawFormulas:
    result = []
    for page, (txt, one) in utila.sync_pages((text, oneline)):
        # determine count
        txt_count = len(txt.content) if txt else 0
        one_count = len(one.content) if one else 0
        # select best
        if one_count > txt_count:
            content = one.content
        else:
            content = txt.content
        current = iamraw.PageContentRawFormula(
            page=page,
            content=list(content),
        )
        result.append(current)
    return result
