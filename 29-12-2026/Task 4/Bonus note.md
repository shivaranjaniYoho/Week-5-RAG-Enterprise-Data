# Why Access Control Must Happen at Retrieval Time

Access control must happen at retrieval time because the system should prevent unauthorized users from receiving restricted document content in the first place.

If access control is applied only in the prompt, restricted information may already have been retrieved and passed to the language model. The model could accidentally include confidential information in its answer.

By filtering documents using the user's role during retrieval, unauthorized chunks are never returned to the model.

For example:
- An employee can access documents marked `all`.
- An HR user can access documents marked `hr` and `all`.

This provides better security and reduces the risk of exposing confidential company information.