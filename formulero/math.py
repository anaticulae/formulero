# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2020-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import configos
import iamraw
import pdfminer.layout
import rawmaker.converter.basic
import utilo

import formulero.config
import formulero.strategy.cluster


class MathConverter(rawmaker.converter.basic.FlippedLayoutAnalyzer):

    def __init__(self, layout=None, merge_strategy=None, layout_resolve=None):
        super().__init__(laparams=layout or formulero.config.NORMAL)
        self.result = []
        self.xdiff_max = 35.0
        if layout == formulero.config.ONELINE:
            self.xdiff_max = 250.0
        if merge_strategy is None:
            merge_strategy = formulero.strategy.cluster.select_formulas
        self.merge_strategy = merge_strategy
        if layout_resolve is None:
            layout_resolve = render_pagecontent
        self.layout_resolve = layout_resolve

    def receive_layout(self, ltpage):
        super().receive_layout(ltpage)
        content = []
        for item in ltpage:
            rendered = utilo.pass_required(
                self.layout_resolve,
                item=item,
                pagenumber=ltpage.pageid,
            )
            if not rendered:
                continue
            content.extend(rendered)
        formulas = utilo.pass_required(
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


RENDER_PAGECONTENT_ALPHARATE_MAX = configos.HV_PERCENT_PLUS(default=50)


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
        location = utilo.roundme(tuple(char.bbox))
        text = char._text  # pylint:disable=W0212
        size = utilo.roundme(char.size)
        if not text:
            utilo.debug(f'empty char: {pagenumber} {location} {size}')
            continue
        if len(text) == 1:
            result.append((location, size, text))
        else:
            # support multiple chars like `fi`
            for single in text:
                # TODO: ADJUST BOUNDING
                result.append((location, size, single))
    return result


def render_noconvert(item):
    if not isinstance(item, pdfminer.layout.LTTextContainer):
        # Figure, line, etc.
        return None
    return item


def token_alpha_rate(text: str) -> float:
    if not text or not text.strip():
        return None
    splitted = text.split()
    alpha = [item for item in splitted if item.isalpha()]
    return len(alpha) / len(splitted)
