# Hybrid Search with Rank Fusion

## Objective
The objective of this task is to combine BM25 keyword search and Vector Search using Reciprocal Rank Fusion (RRF).

## Implementation
- Reused the 600 document chunks from Task 1.
- Combined BM25 and Vector Search results using RRF.
- Added a weight parameter to control the contribution of each search method.
- Tested the same 10 questions using BM25, Vector and Hybrid Search.
- Tested weights from 0.0 to 1.0 in steps of 0.1.

## Reciprocal Rank Fusion

The formula used is:

`score = weight / (60 + BM25 rank) + (1 - weight) / (60 + Vector rank)`

The weight controls the search balance:
- 0.0: Vector Search only.
- 0.5: Equal contribution.
- 1.0: BM25 only.

## Search Comparison

| Search Method | Hits @3 | Hit Rate |
|---|---:|---:|
| BM25 | 8/10 | 80% |
| Vector Search | 6/10 | 60% |
| Hybrid Search (0.5) | 8/10 | 80% |

## Weight Experiment

| BM25 Weight | Vector Weight | Hits | Hit Rate |
|---:|---:|---:|---:|
| 0.0 | 1.0 | 6/10 | 60% |
| 0.1 | 0.9 | 7/10 | 70% |
| 0.2 | 0.8 | 7/10 | 70% |
| 0.3 | 0.7 | 8/10 | 80% |
| 0.4 | 0.6 | 8/10 | 80% |
| 0.5 | 0.5 | 8/10 | 80% |
| 0.6 | 0.4 | 8/10 | 80% |
| 0.7 | 0.3 | 8/10 | 80% |
| 0.8 | 0.2 | 8/10 | 80% |
| 0.9 | 0.1 | 8/10 | 80% |
| 1.0 | 0.0 | 8/10 | 80% |

## Best Weight

The selected weight is **0.3 for BM25 and 0.7 for Vector Search**.

This weight achieved 8 out of 10 correct results (80%). It is the lowest BM25 weight that achieved the maximum hit rate in this experiment.

## Observations
- BM25 is useful for exact keywords, names and identifiers.
- Vector Search helps with meaning-based questions.
- Hybrid Search combines both ranking methods.
- In this dataset, Hybrid Search achieved 80% hit rate at weight 0.5.
- The weight experiment showed that weights from 0.3 to 1.0 achieved the same highest hit rate.

Two questions were not retrieved correctly by any method: the HR-204 code, which is absent from the source documents, and the exact leave status for employee_id 1.

## Conclusion
Hybrid Search combines keyword matching and semantic similarity. In this experiment, a BM25 weight of 0.3 and Vector weight of 0.7 achieved the highest observed hit rate of 80%.

## Files
- `search_baselines.py` - Loads documents and creates the BM25 and Vector indexes.
- `hybrid_search.py` - Implements weighted Reciprocal Rank Fusion.
- `test_hybrid.py` - Compares BM25, Vector and Hybrid Search.
- `weight_experiment.py` - Tests 11 different weights.
- `plot_weights.py` - Generates the weight comparison graph.
- `hybrid_comparison.csv` - Stores search comparison results.
- `weight_results.csv` - Stores weight experiment results.
- `weight_comparison.png` - Bonus graph.