#==============================================================================
# C O P Y R I G H T
#------------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
#==============================================================================

import utilo

import formulero

WORKPLAN = [
    utilo.create_step(
        'text',
        [
            utilo.Pattern('*', 'pdf'),
        ],
        ('text',),
    ),
    utilo.create_step(
        'oneline',
        [
            utilo.Pattern('*', 'pdf'),
        ],
        ('oneline',),
    ),
    utilo.create_step(
        'vspace',
        [
            utilo.Pattern('*', 'pdf'),
        ],
        ('vspace',),
    ),
    utilo.create_step(
        'decide',
        [
            utilo.Pattern('*', 'pdf'),
            utilo.ResultFile(producer='formulero', name='oneline_oneline'),
            utilo.ResultFile(producer='formulero', name='text_text'),
            utilo.ResultFile(producer='formulero', name='vspace_vspace'),
        ],
        ('decide',),
    ),
]


def main():
    utilo.featurepack(
        workplan=WORKPLAN,
        root=formulero.ROOT,
        featurepackage='formulero.features',
        config=utilo.FeaturePackConfig(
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
    path = utilo.rreplace(
        path,
        pattern='formulero__decide_decide',
        replace='rawmaker__formula_formula',
    )
    return path
