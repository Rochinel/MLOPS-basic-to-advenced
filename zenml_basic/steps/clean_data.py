import logging
from abc import ABC, abstractclassmethod

import pandas as pd
from zenml import step

@step
def clean_df(df: pd.DataFrame) -> None:
    """
    Clean the data.

    Args:
        df: The data.
    """
    pass
 