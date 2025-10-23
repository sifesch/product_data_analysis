# Product Data Analysis Challenge

In this project, we tackle a product data analysis challenge to explore, analyze, and process a multi-file dataset for a German HVAC manufacturer to 
1.	Evaluate data quality and consistency.
2.	Define a metadata schema for filtering products.
3.	Document findings and provide insights for further development.

## Table of Contents

- [Product Data Analysis Challenge](#product-data-analysis-challenge)
  - [Table of Contents](#table-of-contents)
- [Quick-Start Setup:](#quick-start-setup)
  - [Dependencies](#dependencies)
  - [Data](#data)
  - [Deployment](#deployment)
  - [Structure of the Project:](#structure-of-the-project)
- [Summary of Findings](#summary-of-findings)
  - [Insights on Product Data](#insights-on-product-data)
    - [IDs](#ids)
    - [Missing Data](#missing-data)
    - [Relationship between Product Files](#relationship-between-product-files)
  - [Insights on ETIM Data](#insights-on-etim-data)
    - [IDs](#ids-1)
    - [Missing Data](#missing-data-1)
    - [Relationship between ETIM Files](#relationship-between-etim-files)
  - [Insights on Relationship between ETIM and Product data](#insights-on-relationship-between-etim-and-product-data)
  - [Metadata Schema Definition](#metadata-schema-definition)
  - [Challenges](#challenges)
  - [Limitations](#limitations)
  - [Further Actions](#further-actions)
    - [Make Meta Data Schema more user friendly.](#make-meta-data-schema-more-user-friendly)
    - [Improve Parametric Search](#improve-parametric-search)
    - [Gain User Insights](#gain-user-insights)
    - [Reduce Setup time](#reduce-setup-time)
    - [Dig Deeper and ensure High Data Quality](#dig-deeper-and-ensure-high-data-quality)
    - [Deploying the Solution](#deploying-the-solution)

# Quick-Start Setup:

## Dependencies

For this challenge Pyhton 3.12.7 was used. Lower version might be compatible. 

Run the following commands in this repository. (Create virtual environment, activate it, and install dependencies in requirements.txt.)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Data

In this project, we utilize the data provided for this challenge (see the following link: https://faceted-wasp-c60.notion.site/data-coding-task).

Unzip the data and store it in the respecitve directories:

- Unzip the ETIM-9.0 folder from the data challenge and store all ETIM-9.0 CSV files in this repository in the folder: data/ETIM-9.0 .
- Unzip the Product folder, navigate to the 11.08.2024 folder, and store all product related files in this repository in the folder data/product . 

## Deployment

The solution is designed for local deployment and can be executed directly within the provided project structure. It requires minimal setup and runs fully offline once the necessary data and dependencies are in place.

After installing dependencies and placing the ETIM and product data into their respective directories, the user can deploy the full pipeline, including data loading, processing, merging, and the parametric search, by running:

```bash
python src/main.py
```

This script automatically:

- Loads all ETIM and product datasets using the configuration files in the config directory.
- Processes and merges the data into a unified master dataset.
- Executes the parametric search based on the predefined user query (config/user_filter.json) and selected metadata schema (config/metadata_schema.json).
- Outputs relevant search results.

The project can also be explored interactively via the analysis.ipynb notebook, which provides a view of the data quality, schema derivation, and parametric search logic.

## Structure of the Project:

```bash
├── config/
│   ├── user_filter.json                # Entry of the user
│   ├── metadata_schema.json            # Choice of possible metadata schemas
│   └── data_types.json                 # Definition of datatypes for numeric/date-like columns
│
├── data/
│   ├── ETIM-9.0/                       # Place ETIM CSV files here
│     └── *.csv                           # ETIM CSVs
│   └── product/                        # Place product CSV files here
│     └── *.csv                           # product CSVs
│
├── results_meta_data_schema/
│   └── *.csv                           # Metadata schema CSVs fulfilling challenge requirements (created while running analysis notebook)
│
├── src/
│   ├── DataLoader.py                   # Loads data from respective directories
│   ├── DataProcessor.py                # Processes and merges data into one master dataset
│   ├── helpers.py                      # Helper functions
│   ├── main.py                         # Runs the Parametric Search based on metadata schema & user query
│   └── ParametricSearch.py             # Core search logic
│
├── analysis.ipynb                      # Main data quality analysis & metadata schema definition
├── requirements.txt                    # Python dependencies
└── README.md                           # (Recommended) Add project documentation here

```

# Summary of Findings

## Insights on Product Data

### IDs

Main keys:
- **Werksartikelnummer**
- **ProduktgruppenID**
- **Attributklasse**
- **Attributwert**
- **Attributname**

### Missing Data

DataFrame artikel:
- Data related to dimensional informaiton with prefixes 'VPE_3', 'VPE_4', and 'VPE_5' is missing completley (Missingness across columns is correlated)
- Data related to dimensional informaiton with prefixes 'VPE_2' is missing in big parts (Missingness across columns is correlated)
- Data related to dimensional information with prefixes 'VPE_1' and 'Einheit' is missing some data ~ 10-15 % (Missingness across columns is correlated)
- Data related to ursprünglichen Verkaufspreis with 'UVP' as prefix is missing completely
- Nachfolgeartikelnummer 2 and 3 are missing completely.
- Esatzteillistennummer, Baujahr_Text, URL, Modellnummer, Alternativartikel, Werknummer_katalaog are missing completley
- Some more columns are also missing data (E.g. Serie, Inhaltseinheit, etc.)

DataFrame artikelattribute:
- Attributeinheit is missing all data
- Attributwer2 is missing almost all data
- Atttributwertbeschreibung is missing almost all data

DataFrame zusaetzliche_artikeltexte & gruppen are complete

### Relationship between Product Files

Product data keys:
- Product data can be mainly keyed on **Werksartikelnummer**. However, gruppen csv does not have such a key. Thus, we need to identify a common key with this csv.
- as the description describes discount and product groups, the key might be in Produktgruppen or Rabatcode ID in aritkel and the key candiates in Gruppen are Gruppennummer and Gruppenart.
- After observing the data with .unique for these potential columns. Produktgruppen ID seems to show similiarties with Gruppennummer. For now I am going to use this as key.
- The product data has only ETIM 8 entries (Attributsystem), however, the provided ETIM Data was in a folder called ETIM-9 indicating a that the provided ETIM files potential contain newer classification system.

## Insights on ETIM Data

### IDs

Patterns of keys:
- VALUEID starts with: EV
- FEATUREID starts with: EF
- ARTGROUPID starts with: EG
- ARTCLASSID starts with: EC

ETIM files and their respective keys:
- ETIMVALUE: VALUEID
- ETIMUNIT: UNITOFMEASID 
- ETIMFEATURE: FEATUREID
- ETIMARTGROUP: ARTGROUPID
- ETIMARTCLASS: ARTCLASSID, ARTGROUPID
- ETIMARTCLASSFEATUREMAP: ARTCLASSID, FEATUREID , UNITOFMEASID, ARTCLASSFEATURENR
- ETIMARTCLASSFEATUREVALUEMAP: VALUEID,
- ETIMARTCLASSSYNONYMMAP: ARTCLASSID , ARTCLASSFEATURENR

### Missing Data

DataFrame ETIMARTCLASS:
- Artclassversiondate is missing completely
- the other columns are complete

DataFrame ETIMARTCLASSFEATUREMAP:
- unitofmeasid is missing completely
- the other columns ar complete

### Relationship between ETIM Files

- ETIMVALUE & ETIMARTCLASSFEATUREVALUEMAP are related and can be mapped with VALUEID key
- ETIMARTCLASSFEATUREVALUEMAP & ETIMARTCLASSFEATUREMAP are related and can be mapped with ARTCLASSFEATURENR key
- ETIMUNIT & ETIMARTCLASSFEATUREMAP are related and can be mapped with UNITOFMEASID key 
- ETIMFEATURE: FEATUREID
- ETIMARTGROUP: ARTGROUPID
- ETIMARTCLASS: ARTCLASSID, ARTGROUPID
- ETIMARTCLASSFEATUREMAP: ARTCLASSID, FEATUREID , UNITOFMEASID, ARTCLASSFEATURENR
- ETIMARTCLASSFEATUREVALUEMAP: VALUEID, 
- ETIMARTCLASSSYNONYMMAP: ARTCLASSID , ARTCLASSFEATURENR

***Important Notes:***
- Due to missing values in the ETIMARTCLASSFEATUREMAP dataframe in the UNITOFMEASID column, we merging might result in loosing information.
- ETIMARTCLASSSYNONYMMAP does contain the ARTCLASSFEATURENR, which might not be an ID. However, it is the only common column with the ETIMARTCLASSFEATUREMAP.
- SORTNR is available in two dataframes. Needs to be addressed.

## Insights on Relationship between ETIM and Product data

Keys across ETIM and Product data are inconsistent!

Candiates for keys to map Product with ETIM Data: 
- Attributklasse --> ARTCLASSID
- Attributname --> FEATUREID
- Attributwert --> VALUEID

Creating one master data file containing all etim and product information was difficutl due to the memory usage during the merge. 

## Metadata Schema Definition

In an initial attempt I solely focused on columns that contained no NAs, only on the product data itself, and also acribic user unfriendly attributes. For identifying reasonable metadata schemas, I utilized combinations from itertools to find combinations of columns in the master product dataframe (the merged product files) such that when grouping by these columns, the maximum number of unique Werksartikelnummer (which identifies the exact product) per group is less than 10. These valid combinations are stored along with their counts in a csv in the direcotry: results_meta_data_schema.

Preliminary findings revealed using itertools takes a lot of time, thus focusing only on 1-3 column combinations to generate fast results. Including NAs is problematic as during grouping nas are not valid categories (Either need to be treated as own category or ignored). Ignoring the NAs still leads to initial acceptable results (Even with questionable benefits for the user as the search seems to be tedious).

All combinations stored in ``results_meta_data_schema/*.csv`` represent valid meta_data_schema, which fulfill the necessary requirements. 
  - To decide on our meta data schema. The choice is relative big. 
  - Thus, including users or product owners in the decision making makes sense. 
  - Therefore a draft of schemas should be created and discussed with users or product owners.
  - The current combinations are however not user friendly as the attributes contain either descriptions or acribic figures as part of the schema, which does most likely not meet user expecation. 
  - Thus, alternative filtering strategies or increaasing the max number of allowed products in the result search might help addressing the issue of a more user friendly search.

The main issue here is that a max. number of 10 products is very restrictive for an exact search based on the given data. There will be a trade off between the max amount of products and the amount of attributes used for the metadata schema.

Revisiting how to combine ETIM and Product Data in a meaningful way, treating NAs as placeholders, and removing acribic columns resulted in two more user friendly metadata schemas that fulfill the requirements:
- 'Kurztext_2' and 'Kurztext_1' 
- 'Kurztext_2' and 'Werkslistenpreis_Preiswert'

As the price represents often driving factors for a user to sell or buy a product, I select the 'Kurztext_2' and 'Werkslistenpreis_Preiswert' as our main metadata schema.

## Challenges

- CSV files were encoded with various Formats (utf-8, UTF-16, and ASCII). 
- Merging Data:
  - Inconsistent keys across ETIM and Product files (E.g. Gruppennummer matches Produktgruppen_ID, Attributklasse and ARTCLASSID)
  - Combining all ETIM and Product DataFrames is not feasible due to memory issues. (Combining all Frames would give a lot more attribute choices for the metadata schema)
- UNITOFMEASID are missing in the ETIMARTCLASSFEATUREMAP resulting in loss of data when merging.
- Search for metadata schema is tricky due to missing values & computational time.
- Overhead of possible combinations when allowing for acribic attributes tha dissect the data almost perfectly (e.g. GTIN or Werksartikelnummer)

## Limitations

- Parametric search works currently rather basic and has no advanced filter possibilities
- Current search for metadata schema supports only **exact** matches and not **lower** or **higher** parameter values.
- The initial suggested Meta Data Schemas contain descriptions of Articles, which is a tedious task for a user to know by heart! 

## Further Actions

### Make Meta Data Schema more user friendly.

- The current metadata schema is satsifiying the requirements, but can be improved drastically. 
  - To address this issue, longer runs for possible combinations of product columns (e.g. allow more attributes in schema) can be made to see if more meanigful combinations might result in that or
- More data can be used for attributes (e.g. extration from longtext)
- Increase maximum count of product results 

### Improve Parametric Search

- Support more complex numeric filtering not only exact search

### Gain User Insights

- Question users to include valuable search attributes in meta_data_schema 
- Do A/B Testing with the two suggested metadata schemas.

### Reduce Setup time

- Create Shell Setup to
  - simplify unzipping files
  - setting up venv
  - installing dependencies

### Dig Deeper and ensure High Data Quality

- Analyze wheter there are wrong entries in the data set
- Extract more information from long text data via regex to verfiy, possibly allowing for identifying a good meta data base schema.
- Integrate check for duplicates

### Deploying the Solution

- Offer the ParametricSearch as a service (e.g. via Streamlit) to gain quick feedback from users in terms of usability of functionality. 
