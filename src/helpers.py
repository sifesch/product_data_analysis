import numpy as np
import pandas as pd
from pathlib import Path
import json

def count_rows_by_prefix(df: pd.DataFrame, column: str, prefixes=None):
    """
    Count the number of rows in a DataFrame where the values in a column
    start with given prefixes.

    Args:
        df (pd.DataFrame): The DataFrame to analyze.
        column (str): Column name to check prefixes.
        prefixes (list): List of prefixes to count. Defaults to ['EV', 'EG', 'EC', 'EF'].

    Returns:
        dict: Dictionary of counts per prefix (np.int64).
    """
    if prefixes is None:
        prefixes = ['EV', 'EG', 'EC', 'EF']
        
    counts = {}
    for prefix in prefixes:
        # Count rows where the value starts with the prefix
        counts[prefix] = np.int64(df[column].astype(str).str.startswith(prefix).sum())
    
    print(f"Counts for column '{column}': {counts}")
    return counts

def load_json(path: str) -> dict:
    """function to load JSON from config folder.

    Args:
        path (str): path where json is stored.

    Returns:
        dict: json
    """
    with open(Path(path), 'r', encoding='utf-8') as f:
        return json.load(f)
    

def fill_na_custom(col: pd.Series) -> pd.Series:
    """custom na function to fill missing values with placeholders

    Args:
        col (str): name of column to fill nas in

    Returns:
        pd.Series: _description_
    """
    if pd.api.types.is_datetime64_any_dtype(col):
        dummy_date = pd.Timestamp('2000-01-01')
        return col.fillna(dummy_date)

    elif col.dtype == object:
        return col.fillna('MISSING')

    else:
        return col.fillna(-1)