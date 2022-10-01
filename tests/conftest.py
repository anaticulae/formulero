# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import power
from utilatest import mp  # pylint:disable=W0611
from utilatest import td  # pylint:disable=W0611

import formulero

pytest_plugins = ['pytester', 'xdist']  # pylint: disable=invalid-name

power.setup(formulero.ROOT)
