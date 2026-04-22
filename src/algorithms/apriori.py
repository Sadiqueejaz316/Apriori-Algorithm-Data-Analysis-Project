from itertools import combinations
import pandas as pd

def get_candidates_1(datafrm):
    temp_candidates = {}
    for index, row in datafrm.iterrows():
        transaction = list(set(row))
        for item in transaction:
            if item in temp_candidates.keys():
                temp_candidates[item] += 1
            else:
                temp_candidates[item] = 1
    return temp_candidates

def generate_L1(d, c, minSupport):
    for key, value in c.items():
        if value >= minSupport:
            d[key] = value
    return d

def join(frequentItemsets, k):
    cand_sets = []
    total_items = list(frequentItemsets.keys())
    singleUniqueElements = set()
    if k > 2:
        for item in set(total_items):
            singleUniqueElements = singleUniqueElements.union(item)
    else:
        singleUniqueElements = set(total_items)

    cand_sets = list(combinations(singleUniqueElements, k))
    return cand_sets

def has_infrequent_subset(item, prevFreqSet, k):
    candSubsets = set(combinations(item, (k - 1)))
    if not candSubsets.issubset(prevFreqSet):
        return True
    return False

def compute_support_count(candidateItemsets, dataFrm):
    candidateSets = {key: 0 for key in candidateItemsets}
    for key, value in candidateSets.items():
        for index, row in dataFrm.iterrows():
            if set(key).issubset(set(row)):
                candidateSets[key] += 1
    return candidateSets

def prune_itemsets(k, candidateItemsets, previousFrequentItemsets, minSupport, dataFrm):
    prevFreqSet = set(previousFrequentItemsets)
    for item in list(candidateItemsets):
        if has_infrequent_subset(item, prevFreqSet, k):
            candidateItemsets.remove(item)

    candidates = compute_support_count(candidateItemsets, dataFrm)
    print("Candidates after pruning:\\n", candidates)
    return candidates

def generate_lk(candidateItemsets, minSupport):
    frequentItemsets = {}
    for item, count in candidateItemsets.items():
        if count >= minSupport:
            frequentItemsets[item] = count
    return frequentItemsets

def generate_subsets(itemset):
    subsets = []
    for i in range(1, len(itemset)):
        subsets.extend(combinations(itemset, i))
    return [set(s) for s in subsets]

def perform_apriori(dataFrm, minSupportPercentage):
    minSupport = round((minSupportPercentage / 100.0) * len(dataFrm.index))
    print('Minimum Support Count = ', minSupport)
    
    candidateItemsets = get_candidates_1(dataFrm)
    frequentItemsets = {}
    frequentItemsets = generate_L1(frequentItemsets, candidateItemsets, minSupport)

    iteration = 1
    finalFrequentItemsets = {}
    finalFrequentItemsets.update(frequentItemsets)

    print('Set of frequent itemsets L1 : \\n')
    for key, value in frequentItemsets.items():
        print(key, ' : ', value)
    
    while True:
        iteration += 1
        candidateItemsets = join(frequentItemsets, iteration)
        candidateItemsets = prune_itemsets(iteration, candidateItemsets,
                                          frequentItemsets, minSupport, dataFrm)
        frequentItemsets = generate_lk(candidateItemsets, minSupport)
        finalFrequentItemsets.update(frequentItemsets)
        
        if bool(frequentItemsets):
            print('Set of frequent itemsets L', iteration, ': \\n')
            for key, value in frequentItemsets.items():
                print(key, ' : ', value, '\\n')

        if len(frequentItemsets) == 0:
            break
            
    return finalFrequentItemsets

def generate_association_rules(frequentItemsets, minConfidence):
    association_rules = []
    
    # Restructure frequent itemsets by size to make rule generation easier
    freq_by_size = {}
    for itemset, count in frequentItemsets.items():
        if isinstance(itemset, tuple):
            size = len(itemset)
            items = set(itemset)
        else:
            size = 1
            items = {itemset}
        if size not in freq_by_size:
            freq_by_size[size] = {}
        freq_by_size[size][frozenset(items)] = count

    for itemset_size, itemsets in freq_by_size.items():
        if itemset_size >= 2:
            for itemset in itemsets:
                subsets = generate_subsets(itemset)
                for subset in subsets:
                    remaining = itemset.difference(subset)
                    
                    # Need to find the support of the subset
                    subset_size = len(subset)
                    subset_support = freq_by_size.get(subset_size, {}).get(frozenset(subset), 0)
                    
                    if subset_support > 0:
                        confidence = itemsets[itemset] / subset_support
                        if confidence >= minConfidence:
                            rule = (subset, remaining, confidence)
                            association_rules.append(rule)

    return association_rules

def sampled_apriori(df, minSupPercent, samplingFactor):
    df_sample = df.sample(frac=samplingFactor).reset_index(drop=True)
    minSupPercent = minSupPercent * 0.9
    return perform_apriori(df_sample, minSupPercent)
