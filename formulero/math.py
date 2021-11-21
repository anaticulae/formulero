# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2020-2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import configo
import iamraw
import pdfminer.layout
import rawmaker.converter.basic
import utila

import formulero.strategy.cluster


class MathConverter(rawmaker.converter.basic.FlippedLayoutAnalyzer):

    def __init__(self, layout=None, merge_strategy=None):
        super().__init__(laparams=layout or LAYOUT)
        self.result = []
        self.xdiff_max = 35.0
        if layout == ONELINE:
            self.xdiff_max = 250.0
        if merge_strategy is None:
            merge_strategy = formulero.strategy.cluster.select_formulas
        self.merge_strategy = merge_strategy

    def receive_layout(self, ltpage):
        super().receive_layout(ltpage)
        content = []
        for item in ltpage:
            rendered = render_pagecontent(item, pagenumber=ltpage.pageid)
            if not rendered:
                continue
            content.extend(rendered)
        formulas = utila.pass_required(
            self.merge_strategy,
            items=content,
            xdiff_max=self.xdiff_max,
            pagenumber=ltpage.pageid,
        )
        if not formulas:
            return
        pageformulas = iamraw.PageContentRawFormula(
            content=formulas,
            page=ltpage.pageid,
        )
        self.result.append(pageformulas)

    def close_document(self) -> iamraw.PageContentRawFormulas:
        # TODO: RENAME THIS METHOD
        result = list(self.result)
        self.result.clear()
        return result


# TODO: VERIFY THIS CONFIG
LAYOUT = pdfminer.layout.LAParams(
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

RENDER_PAGECONTENT_ALPHARATE_MAX = configo.HV_PERCENT_PLUS(default=50)


def render_pagecontent(item, pagenumber):
    """Collect all figures."""
    if not isinstance(item, pdfminer.layout.LTTextContainer):
        # Figure, line, etc.
        return None
    result = []
    lines = item._objs  # pylint:disable=W0212
    if len(lines) > 1:
        # TODO: HANDLE WITH OTHER ANA
        # multiline could not be a formular
        return None
    content = lines[0]
    if len(content) >= 50:
        # TODO: REPLACE THIS BAD SELECTOR
        raw = ''.join([char._text for char in content._objs])  # pylint:disable=W0212
        alpharate = token_alpha_rate(raw)
        if alpharate and alpharate > RENDER_PAGECONTENT_ALPHARATE_MAX:
            # may a list of words
            return None
    # text = content.get_text().strip()
    # whitequote = len([item for item in text if item == ' ']) / len(text)
    for char in content._objs:  # pylint:disable=W0212
        if isinstance(char, pdfminer.layout.LTAnno):
            continue
        location = utila.roundme(tuple(char.bbox))
        text = char._text  # pylint:disable=W0212
        size = utila.roundme(char.size)
        if not text:
            utila.debug(f'empty char: {pagenumber} {location} {size}')
            continue
        if len(text) == 1:
            result.append((location, size, text))
        else:
            # support multiple chars like `fi`
            for single in text:
                # TODO: ADJUST BOUNDING
                result.append((location, size, single))
    return result


def token_alpha_rate(text: str) -> float:
    if not text or not text.strip():
        return None
    splitted = text.split()
    alpha = [item for item in splitted if item.isalpha()]
    return len(alpha) / len(splitted)
