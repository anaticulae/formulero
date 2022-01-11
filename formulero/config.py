# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import pdfminer.layout

# TODO: VERIFY THIS CONFIG
NORMAL = pdfminer.layout.LAParams(
    line_overlap=0.3,
    line_margin=0.001,
    word_margin=0.0001,
    char_margin=5.0,
    detect_vertical=True,
)

# TODO: UNITE WITH RAWMAKER?
ONELINE = pdfminer.layout.LAParams(
    boxes_flow=1.0,
    line_overlap=0.3,
    line_margin=0.5,
    # word_margin=0.5,
    # char_margin=100.0,
    detect_vertical=True,
)

VSPACE = pdfminer.layout.LAParams(
    boxes_flow=0.5,
    line_overlap=0.05,
    char_margin=100.0,
    detect_vertical=True,
)
