import logging

import pandas as pd
from zenml import step

class IngestData: 
    """
    ingest data from datapath
    """
    def __init__(self, data_path: str):
        """
        Initialize the IngestData class.

        Args:
            data_path: Path to the data.
        """
        self.data_path = data_path
    
    def get_data(self):
        """
        Get the data from the data_path.

        Returns:
            pd.DataFrame: The data.
        """
        logging.info("Ingesting data from %s", self.data_path)
        df = pd.read_csv(self.data_path)
        return df

@step
def ingest_df(data_path: str) -> pd.DataFrame:
    """
    Ingest data from the data_path.

    Args:
        data_path: Path to the data.

    Returns:
        pd.DataFrame: The ingested data.
    """
    try:
        ingest_data = IngestData(data_path)
        df = ingest_data.get_data()
        return df
    except Exception as e:
        logging.error(f"Error while ingesting data: {e}")
        raise