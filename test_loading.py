"""Quick test: verify data loading works correctly."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.data_loader import load_all_data

domestic_df, intl_df, combined = load_all_data()

print("\n\nDomestic head:")
print(domestic_df.head(5).to_string(index=False))
print("\nInternational head:")
print(intl_df.head(5).to_string(index=False))
print("\nDatasets combined:", combined)
