import pandas as pd
from config.logger import logger
import numpy as np


def add_rejection_reason(df , condition , reason):
    condition = condition.fillna(False)

    df.loc[condition, "rejection_reason"] += (
        reason + ';'
    )


    


