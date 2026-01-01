import os
from meilisearch import Client

MEILISEARCH_URL = os.getenv("MEILISEARCH_URL", "http://meilisearch:7700")
MEILISEARCH_MASTER_KEY = os.getenv("MEILISEARCH_MASTER_KEY")

client = Client(MEILISEARCH_URL, MEILISEARCH_MASTER_KEY)

# Index configuration
INDEX_NAME = 'cars'
SEARCHABLE_ATTRIBUTES = ['vehicle', 'make', 'model']
FILTERABLE_ATTRIBUTES = ['price', 'year', 'make', 'model', 'fuel_type', 'transmission_type', 'drive_type']

def create_index():
    """Create and configure the cars index"""
    try:
        index = client.create_index(INDEX_NAME, {'primaryKey': 'id'})
    except Exception:
        # Index might already exist
        index = client.get_index(INDEX_NAME)

    # Configure searchable and filterable attributes
    index.update_searchable_attributes(SEARCHABLE_ATTRIBUTES)
    index.update_filterable_attributes(FILTERABLE_ATTRIBUTES)

    return index

def get_index():
    """Get the cars index"""
    return client.get_index(INDEX_NAME)