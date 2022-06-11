#==============================================================================
# C O P Y R I G H T
#------------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
#==============================================================================

import utila

import formulero

WORKPLAN = [
    utila.create_step(
        'text',
        [
            utila.Pattern('*', 'pdf'),
        ],
        ('text',),
    ),
    utila.create_step(
        'oneline',
        [
            utila.Pattern('*', 'pdf'),
        ],
        ('oneline',),
    ),
    utila.create_step(
        'vspace',
        [
            utila.Pattern('*', 'pdf'),
        ],
        ('vspace',),
    ),
    utila.create_step(
        'decide',
        [
            utila.Pattern('*', 'pdf'),
            utila.ResultFile(producer='formulero', name='oneline_oneline'),
            utila.ResultFile(producer='formulero', name='text_text'),
            utila.ResultFile(producer='formulero', name='vspace_vspace'),
        ],
        ('decide',),
    ),
]


def main():
    utila.featurepack(
        workplan=WORKPLAN,
        root=formulero.ROOT,
        featurepackage='formulero.features',
        config=utila.FeaturePackConfig(
            description=formulero.DESCRIPTION,
            multiprocessed=True,
            name=formulero.PROCESS,
            pages=True,
            profileflag=True,
            singleinput=True,
            verboseflag=True,
            rename=rename,
            version=formulero.__version__,
        ),
    )


def rename(path):
    if not isinstance(path, str):
        path = [rename(item) for item in path]
        return path
    path = utila.rreplace(
        path,
        pattern='formulero__decide_decide',
        replace='rawmaker__formula_formula',
    )
    return path
