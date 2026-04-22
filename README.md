# Apriori Algorithm Data Analysis Project

This project implements the Apriori algorithm for mining frequent itemsets and generating association rules from the Adult Data Set. The project has been refactored into a modular, maintainable Python structure, moving away from a monolithic Jupyter Notebook.

## Project Structure

```
.
├── adult.data.csv       # Dataset used for association rule mining
├── main.py              # Main entry point for the application
├── requirements.txt     # Python dependencies
└── src/
    ├── algorithms/      # Contains the core Apriori algorithm logic
    ├── data/            # Data loading and preprocessing modules
    └── utils/           # Utilities for visualization and timing
```

## Features
- **Data Loading & Preprocessing:** Cleans and bins continuous features in the Adult dataset to prepare it for the Apriori algorithm.
- **Apriori Algorithm Implementation:** Mines frequent itemsets based on a customizable minimum support.
- **Association Rule Generation:** Extracts strong association rules from frequent itemsets based on minimum confidence.
- **Visualizations:** Plots support counts and execution times across different frequent itemset lengths.

## Installation

1. Clone the repository:
   ```bash
   git clone <your-repository-url>
   cd <repository-directory>
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

To run the data analysis pipeline, simply execute the `main.py` script:

```bash
python main.py
```

This will:
1. Load and preprocess the `adult.data.csv` dataset.
2. Run the Apriori algorithm.
3. Generate association rules.
4. Display visualizations.
