from DataLoader import DataLoader
from DataProcessor import DataProcessor
from ParametricSearch import ParametricSearch
from helpers import load_json

if __name__ == '__main__':

    print('Loading Data')
    prod_data_loader = DataLoader(data_dir='data/product')
    prod_dict = prod_data_loader.dataframes
    etim_dict = DataLoader(data_dir='data/ETIM-9.0').dataframes

    print('Processing Data')
    processor = DataProcessor(product_data_dict = prod_dict, etim_data_dict = etim_dict)
    product_master_data = processor.product_master_data_extended

    user_filters = load_json('config/user_filter.json')

    search = ParametricSearch(product_master_data=product_master_data, schema_path = 'config/metadata_schema.json', artikel_data = prod_data_loader.dataframes['artikel'])
    master_product_data_filtered, product_data_filtered = search.filter_products(user_filters, schema_choice='SCHEMA_USER_FRIENDLY_B')

    print('Search Result: ')
    print(product_data_filtered)