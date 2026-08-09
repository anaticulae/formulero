# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2020-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import iamraw
import pdfminer.layout
import pdfminer.pdfdocument
import pdfminer.pdfinterp
import pdfminer.pdfpage
import rawmaker.reader
import serializeraw
import utilo

import formulero.math


def work(path: str, pages: tuple = None) -> str:
    with rawmaker.reader.read(path) as pdf:
        formulas = extract_content(pdf, pages=pages)
    dumped = serializeraw.dump_rawformulas(formulas)
    return dumped


def extract_content(
    document: pdfminer.pdfdocument.PDFDocument,
    pages: tuple = None,
    layout: pdfminer.layout.LAParams = None,
    merge_strategy: callable = None,
    layout_resolve: callable = None,
) -> iamraw.PageContentRawFormulas:
    pages = (pages,) if isinstance(pages, int) else pages
    # use char based approach
    device = formulero.math.MathConverter(
        layout=layout,
        merge_strategy=merge_strategy,
        layout_resolve=layout_resolve,
    )
    interpreter = pdfminer.pdfinterp.PDFPageInterpreter(device.rsrcmgr, device)
    # Processing layout
    with utilo.SkipCollector(pages) as collector:
        pdfpages = pdfminer.pdfpage.PDFPage.create_pages(document)
        for index, page in enumerate(pdfpages):
            if collector.skip(index):
                continue
            device.pageno = index
            interpreter.process_page(page)
    result = device.close_document()
    return result
