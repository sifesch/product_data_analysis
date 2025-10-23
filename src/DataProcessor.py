import pandas as pd
from helpers import load_json
from pathlib import Path

class DataProcessor:
    """Class that handles creation and storing of master data sets. 
    """
    def __init__(self, product_data_dict: dict, etim_data_dict:dict, data_type_config_path:Path = 'config/data_types.json'):
        self.prod_data_dict = product_data_dict
        self.etim_data_dict = etim_data_dict
        self.data_type_config = load_json(data_type_config_path)
        self.product_master_data = self._main_product_data_preparation()
        self.product_master_data_extended = self._combine_product_and_relevant_etim_data()

    def _main_product_data_preparation(self) -> pd.DataFrame:
        """main workflow to prepare master product DataFrame

        Returns:
            pd.DataFrame: merged and cleaned product data
        """
        product_master_data = self._combine_product_data()
        product_master_data = self._remove_cols_full_nas(df = product_master_data)
        product_master_data = self._parse_date_columns(df=product_master_data, date_columns = self._get_date_columns(product_etim = "Product_Columns"))
        product_master_data = self._parse_numeric_columns(df=product_master_data, numeric_columns = self._get_numeric_columns(product_etim = "Product_Columns"))
        return product_master_data

    def _combine_product_data(self) -> pd.DataFrame:
        """function to merge product data to one master product data set

        Returns:
            pd.DataFrame: master product DataFrame
        """
        prod_master_df = pd.merge(self.prod_data_dict['artikel'],self.prod_data_dict['artikelattribute'],how='left',on='Werksartikelnummer')
        prod_master_df = pd.merge(prod_master_df,self.prod_data_dict['zusaetzliche_artikeltexte'],how='left',on='Werksartikelnummer')
        prod_master_df = pd.merge(prod_master_df,self.prod_data_dict['gruppen'],how='left',left_on='Produktgruppen_ID',right_on='Gruppennummer')
        return prod_master_df
    
    def _combine_product_and_relevant_etim_data(self) -> pd.DataFrame:
        prod_master_df_extended = pd.merge(self.product_master_data, self.etim_data_dict['ETIMARTCLASS'], how = 'left', left_on = 'Attributklasse', right_on = 'ARTCLASSID')
        prod_master_df_extended = pd.merge(prod_master_df_extended, self.etim_data_dict['ETIMARTGROUP'], how = 'left', on = 'ARTGROUPID')

        return prod_master_df_extended

    def combine_etim_data(self) -> pd.DataFrame:
        """function to combine all etim csv files.

        Returns:
            pd.DataFrame: the master etim data set merged on all data
        """
        etim_value = self.etim_data_dict['ETIMVALUE']
        etim_unit = self.etim_data_dict['ETIMUNIT']
        etim_feature = self.etim_data_dict['ETIMFEATURE']
        etim_artgroup = self.etim_data_dict['ETIMARTGROUP']
        etim_artclass = self.etim_data_dict['ETIMARTCLASS']
        etim_class_feature_map = self.etim_data_dict['ETIMARTCLASSFEATUREMAP']
        etim_class_feature_value_map = self.etim_data_dict['ETIMARTCLASSFEATUREVALUEMAP']
        etim_class_synonym_map = self.etim_data_dict['ETIMARTCLASSSYNONYMMAP']

        etim_master = pd.merge(etim_artclass, etim_artgroup, on='ARTGROUPID', how='left')
        etim_master = pd.merge(etim_master, etim_class_feature_map, on='ARTCLASSID', how='left')
        etim_master = pd.merge(etim_master, etim_feature, on='FEATUREID', how='left')
        etim_master = pd.merge(etim_master, etim_unit, on='UNITOFMEASID', how='left')
        etim_master = pd.merge(etim_master, etim_class_synonym_map, on='ARTCLASSID', how='left')
        etim_value_master = pd.merge(etim_class_feature_value_map, etim_value, on='VALUEID', how='left')

        etim_master_extended = pd.merge(etim_master, etim_value_master,on='ARTCLASSFEATURENR', how = 'left', suffixes=('_valuemap', '_featuremap'))
        etim_master_extended.dropna(axis=1, how='all', inplace=True)

        return  etim_master_extended

    def _get_date_columns(self, product_etim:str = "Product_Columns"):
        return self.data_type_config[product_etim]["date_columns"]

    def _get_numeric_columns(self, product_etim:str = "Product_Columns"):
        return self.data_type_config[product_etim]["numeric_columns"]

    def _remove_cols_full_nas(self, df: pd.DataFrame) -> pd.DataFrame:
        """Remove columns that only contain NAs

        Args:
            df (pd.DataFrame): data to remove columsn with full NAs
        """
        df.dropna(axis=1, how='all', inplace=True)
        print(f" After NA Removal: {df.shape}")
        return df

    def _parse_date_columns(self, date_columns: list, df: pd.DataFrame, input_date_format = '%d%m%Y') -> pd.DataFrame:
        """function to parse a list of column names in dataframe to dateformat

        Args:
            date_columns (list): list of column names to parse to date
            df (pd.DataFrame): df containing the column names to parse to date format

        Returns:
            pd.DataFrame: df with date columns parsed in right format
        """
        for col in date_columns:
            df[col] = pd.to_datetime(df[col], format = input_date_format, errors='coerce')
        return df
    
    def _parse_numeric_columns(self, numeric_columns: list, df: pd.DataFrame):
        """parse selected columns to numeric types

        Args:
            numeric_columns_list (list): list of columns to parse to numeric type
        """
        for col in numeric_columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
        return df
        
    def store_product_data(self) -> None:
        self.product_master_data.to_csv('data/processed/master_product_data.csv', index=False, encoding='utf-8')
