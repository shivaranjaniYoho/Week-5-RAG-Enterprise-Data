# BM25 and Vector Search Baselines

## Objective
The objective of this task is to compare keyword-based BM25 search with semantic Vector Search using the document chunks created in Task 1.

## Implementation
- Loaded 600 chunks from the Task 1 output JSON files.
- Created a BM25 index using `rank_bm25`.
- Created a Vector Search index using the `all-MiniLM-L6-v2` sentence transformer model.
- Implemented `bm25_search(query, k)` and `vector_search(query, k)`.
- Tested 10 questions and checked whether the correct result appeared in the top 3.

## Comparison Results

| Question | BM25 hit (Y/N) | Vector hit (Y/N) |
|---|---|---|
| What does company policy say about workplace safety? | Y | Y |
| Which HR rules describe professional behaviour? | Y | Y |
| How can employees apply for annual leave? | Y | Y |
| Find employee_id 1 in Chennai | Y | N |
| What is the leave status for employee_id 1? | N | N |
| Find the exact employee name Employee_1 | Y | Y |
| Find policy code HR-204 | N | N |
| Where can staff request time off? | Y | N |
| What rules should staff follow to keep the workplace secure? | Y | Y |
| Find the record with leave_id 1 | Y | Y |

## BM25 vs Vector Search

1. BM25 performs well when a question contains exact keywords, employee names, IDs, or codes.
2. Vector Search is useful for meaning-based questions because it understands semantic similarity.
3. BM25 may miss results when the query uses different words from the document.
4. Vector Search may retrieve related but incorrect records, especially when exact IDs are important.

## Observation
BM25 retrieved the correct source for 8 out of 10 questions, while Vector Search retrieved the correct source and keyword combination for 6 out of 10 questions. Both methods missed the HR-204 search because that code is not present in the source documents. Both also missed the exact leave status for employee_id 1 in the top 3 results.

## Files
- `search_baselines.py` - Loads chunks and creates BM25 and Vector Search indexes.
- `test_baselines.py` - Tests 10 questions and compares the results.
- `comparison_results.csv` - Stores the comparison table.

## Conclusion
BM25 performed better on this test dataset. Vector Search was useful for semantic questions, but exact keyword matching was more reliable for several of the tested queries.