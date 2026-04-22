import os
import time
from src.data.loader import load_data
from src.data.preprocessor import clean_and_bin_data
from src.algorithms.apriori import perform_apriori, generate_association_rules
from src.utils.visualization import plot_support_counts, plot_execution_times

def main():
    # 1. Load data
    data_path = "adult.data.csv"
    if not os.path.exists(data_path):
        print(f"Error: Could not find {data_path}. Please make sure it exists in the current directory.")
        return
        
    print("Loading data...")
    adult_data = load_data(data_path)
    
    # 2. Preprocess data
    print("Preprocessing data...")
    df = clean_and_bin_data(adult_data)
    print(df.head())
    
    # 3. Perform Apriori
    print("Running Apriori algorithm...")
    minSupportPercentage = 80
    minConfidence = 0.8
    
    start_time = time.time()
    finalFrequentItemsets = perform_apriori(df, minSupportPercentage)
    total_time = time.time() - start_time
    print(f"\nTotal Execution Time: {total_time:.4f} seconds")
    
    # 4. Generate Association Rules
    print("Generating association rules...")
    association_rules = generate_association_rules(finalFrequentItemsets, minConfidence)
    print("Total association rules:", len(association_rules))
    for rule in association_rules:
        print("Rule:", rule)
        
    # 5. Visualizations (Example using mock data as plotted in the original notebook)
    frequent_itemsets_names = ['L1', 'L2', 'L3', 'L4']
    support_counts = [18097, 142.9, 19009, 0] # Using original values as an example
    execution_times = [0, 30, 80, 140]
    
    print("Showing plots...")
    plot_support_counts(frequent_itemsets_names, support_counts)
    plot_execution_times(frequent_itemsets_names, execution_times)

if __name__ == "__main__":
    main()
