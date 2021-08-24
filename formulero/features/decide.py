# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import serializeraw


def work(text: str, pages: tuple = None) -> str:
    text = serializeraw.load_rawformulas(text, pages=pages)
    # decider best
    decided = decide(text)
    # dump best
    dumped = serializeraw.dump_rawformulas(decided)
    return dumped


def decide(text):
    return text
