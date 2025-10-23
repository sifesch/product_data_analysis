from pathlib import Path
import pandas as pd
import chardet

class DataLoader:
    """
    Simple DataLoader: loads all CSV files from a given directory.
    Stores datasets in a dictionary keyed by filename (without suffix).
    Stores encoding dataframe to store the encoding of each file, keyed by filename.
    """
    def __init__(self, data_dir: str):
        self.data_dir = Path(data_dir)
        self.dataframes = {}
        self._load_csvs()

    def _load_csvs(self) -> None:
        """Function to load all CSV files in a defined data directory."""

        # Get the list of Path obejects
        csv_files = list(self.data_dir.glob("*.csv"))

        # Loop through the list of csv files,
        for file in csv_files:
            try:
                df_name = file.stem # get name of csv file
                encoding = self._check_encoding(file)
                self._load_single_csv(df_name = df_name, file = file, encoding = encoding)

            except Exception as e:
                print(f"Failed to load {file.name}: {e}")

        self.dataframes = dict(sorted(self.dataframes.items()))

    def _check_encoding(self, file: Path) -> str:
        """Detect the encoding of a CSV file using chardet.

        Args:
            file (Path): Path object containing the CSV file

        Returns:
            str: respective encoding of the CSV file.
        """
        with open(file, "rb") as f:
            rawdata = f.read()
            result = chardet.detect(rawdata)
            encoding = result["encoding"]
        return encoding

    def _load_single_csv(self, df_name: str, file: Path, encoding: str) -> None:
        """ helper function to load a single CSVs in the dictionary of the class.
        keyed by the name of the csv file.

        Args:
            df_name (str): name of the dataframe based on file name.
            file (Path): respective Path Object containing the information.
            encoding (str): type of encoding of the csv file.
        """
        self.dataframes[df_name] = pd.read_csv(
                file,
                sep=";",
                encoding=encoding,
                engine="python"
                )