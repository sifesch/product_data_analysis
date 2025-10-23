import pandas as pd 
from helpers import load_json

class ParametricSearch:
    """class for parametric seach based on user input, metadata schema, and master product data.
    Allows for search of various meta data schemas within a master product data frame.

    Search is executed through filter_products function, which returns 
    the filtered master product data and the respective filtered artikel dataframe
    """
    def __init__(self, product_master_data:pd.DataFrame, schema_path: str, artikel_data:pd.DataFrame):
        """init of product_master_data df and path of metadata_schema,

        Args:
            product_master_data (pd.DataFrame): _description_
            schema_path (str): _description_
        """
        self.products_master_data = product_master_data
        self.schema = load_json(schema_path)
        self.artikel_data = artikel_data
        
    def filter_products(self, user_filters: dict, schema_choice: str = 'SCHEMA_USER_FRIENDLY_B') -> tuple[pd.DataFrame, pd.DataFrame]:
        """
        Filter products based on metadata schema and exact user input values.

        Args:
            user_filters (dict): 
        """
        df = self.products_master_data.copy()

        # Loop through each user-selected field to filter exact matches
        for search_field, value in user_filters.items():
            field_meta = self.schema[schema_choice].get(search_field)
            if not field_meta:
                print(f'Field {search_field} is not available in Meta Data Schema')
                continue

            # Exact match filtering
            df = df[df[search_field] == value]

        # Filtering for articles that match filter criterion
        werksartikel_nummer_list = df['Werksartikelnummer'].unique()
        unique_artikel_df = self._get_product_data_based_on_ID(werksartikel_nummer_list)

        return df, unique_artikel_df

    def _get_product_data_based_on_ID(self, filtered_werksartikelnummer_list: list) -> pd.DataFrame:
        """get only artikel data based on Werksartikelnummer

        Args:
            filtered_data (pd.DataFrame): master product data after applied filters

        Returns:
            pd.DataFrame: Only unique artikels without any extra data
        """
        return self.artikel_data[self.artikel_data['Werksartikelnummer'].isin(filtered_werksartikelnummer_list)]
    
    # TODO define Advanced filtering methods.

