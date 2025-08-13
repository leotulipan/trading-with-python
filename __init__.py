__docformat__ = 'restructuredtext'

__version__ = '0.0.13.2'

from datetime import datetime
import os

# Skip heavy imports in lightweight environments (e.g., tests) if flag is set
if not os.getenv('WORKSPACE_LIGHT_IMPORTS'):
    import numpy as np
    import pandas as pd
    pd.options.display.mpl_style = 'default'  # make nicer plots

    from lib.functions import *  # noqa: F401,F403
    from lib.csvDatabase import HistDataCsv  # noqa: F401
    from lib.backtest import Backtest  # noqa: F401