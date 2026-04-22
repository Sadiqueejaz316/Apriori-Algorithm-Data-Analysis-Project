import matplotlib.pyplot as plt

def plot_support_counts(frequent_itemsets_names, support_counts):
    plt.figure(figsize=(8, 6))
    plt.bar(frequent_itemsets_names, support_counts)
    plt.xlabel('Frequent Itemsets')
    plt.ylabel('Support Count')
    plt.title('Support Count of Frequent Itemsets')
    plt.show()

def plot_execution_times(frequent_itemsets_names, execution_times):
    plt.figure(figsize=(8, 6))
    plt.plot(frequent_itemsets_names, execution_times, marker='o', linestyle='-', color='blue')
    plt.xlabel('Number of Frequent Itemsets')
    plt.ylabel('Execution Time (seconds)')
    plt.title('Execution Time vs. Number of Frequent Itemsets')
    plt.grid(True)
    plt.show()
