# AI-300 Practical Roadmap: Azure AI Search & RAG

## Project

**DevOps Knowledge Assistant** --- a hands-on RAG application using
Azure AI Search Basic, Azure AI Foundry embeddings, and GPT-4.1-mini.

## Progress

**10 of 20 activities completed** (based on the activity checklist
below).

------------------------------------------------------------------------

## Phase 1 -- Azure AI Search fundamentals

  ------------------------------------------------------------------------------
  \#                Activity          What you'll practise     Status
  ----------------- ----------------- ------------------------ -----------------
  1                 Create Azure AI   Basic tier, region,      Complete
                    Search            replicas, partitions     

  2                 Connect using     Endpoint, API key,       Complete
                    Python SDK        SearchClient             

  3                 Create Search     Fields, data types,      Complete
                    Index             vector profile           

  4                 Configure         text-embedding-3-small   Complete
                    embedding model                            

  5                 Document          Read documents and       Complete
                    ingestion         extract content          

  6                 Chunking and      Split text and generate  Complete
                    embeddings        vectors                  

  7                 Upload documents  Upload vectors and       Complete
                                      metadata to index        
  ------------------------------------------------------------------------------

## Phase 2 -- Search capabilities

  -----------------------------------------------------------------------
  \#                Activity          What you'll       Status
                                      practise          
  ----------------- ----------------- ----------------- -----------------
  8                 Keyword search    BM25, text        Complete
                                      matching          

  9                 Vector search     Similarity        Complete
                                      search, top-K     

  10                Hybrid search     Keyword +         Complete
                                      vector +          
                                      Reciprocal Rank   
                                      Fusion (RRF)      

  11                Semantic ranking  Semantic          Next
                                      configuration and 
                                      reranking         

  12                Metadata          Filter by source, Planned
                    filtering         category and      
                                      document type     

  13                Search tuning     Search fields,    Planned
                                      scoring and       
                                      retrieval         
                                      relevance         

  14                Vector search     HNSW parameters,  Planned
                    tuning            exhaustive KNN    
                                      and dimensions    
  -----------------------------------------------------------------------

## Phase 3 -- Advanced RAG implementation

  -----------------------------------------------------------------------
  \#                Activity          What you'll       Status
                                      practise          
  ----------------- ----------------- ----------------- -----------------
  15                Advanced chunking Token-based       Planned
                                      chunks, overlap   
                                      and chunk size    

  16                RAG prompt        System prompts,   Planned
                    engineering       grounding and     
                                      context           

  17                Source citations  Return document   Planned
                                      references with   
                                      answers           

  18                Hallucination     Relevance         Planned
                    control           thresholds and    
                                      fallback          
                                      responses         

  19                RAG evaluation    Relevance,        Planned
                                      groundedness and  
                                      answer quality    

  20                RAG optimisation  Compare retrieval Planned
                                      strategies and    
                                      improve results   
  -----------------------------------------------------------------------

## Phase 4 -- Prompt flow practice

After the 20 activities above, practise:

1.  Understand Prompt flow architecture.
2.  Create a flow with inputs and outputs.
3.  Add Python tool nodes.
4.  Add Azure AI Search retrieval.
5.  Add LLM prompt nodes.
6.  Connect the nodes into a RAG flow.
7.  Run batch testing.
8.  Evaluate output quality.

## Working method

For each activity:

1.  **Concept:** Understand what the Azure service or feature does.
2.  **Implementation:** Configure it in Azure or Python.
3.  **Hands-on:** Execute the code.
4.  **Testing:** Validate the results.
5.  **AI-300 preparation:** Review relevant exam concepts and scenarios.
6.  **Cost check:** Identify any additional Azure charges.

Mark an activity complete only after it has been implemented and tested.
Avoid creating unnecessary Azure resources.

## Next activity: 11 -- Semantic ranking

**Objective:** Improve search result relevance using Azure AI Search
Semantic Ranker.

Topics: - Semantic configurations. - Title and content fields. -
Semantic ranking. - Hybrid search with semantic ranking. - Comparing
results before and after reranking.

**Deliverable:** An improved search pipeline with measurable retrieval
differences.

------------------------------------------------------------------------

## Project cost reminders

-   Azure AI Search Basic is billed while the service exists, including
    idle time.
-   Keep replicas and partitions at the minimum needed for this demo.
-   Monitor model token usage.
-   Avoid unnecessary compute resources.
-   Delete billable resources when the practice session is finished, if
    they are no longer needed.
-   Check Azure Cost Analysis after each session.

## Current project components

-   Azure AI Search: Basic tier
-   Embedding model: text-embedding-3-small
-   Chat model: GPT-4.1-mini (deployed in a separate Foundry project)
-   Python SDKs: Azure Search Documents and OpenAI
-   Sample knowledge base: AKS, Azure VM and Terraform text documents
