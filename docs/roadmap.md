Roadmap (proposed, no completion claims)
Phase	Scope	Exit evidence
0	Git, docs, Python, tests, CI	Both environments verified, reviewed PRs, green baseline checks
1	Bitcoin ingestion and historical dataset	Real provenance, schema, retries, replay distinction, reproducible tests
2	Storage and baseline historical ML	Validated dataset, leakage-aware splits, metrics and error analysis
3	FastAPI and minimal investigation UI	End-to-end demo with evidence and human review
4	Kafka, Flink, ClickHouse	Measured need, replay/recovery and duplicate handling tests
5	Transaction graphs, Neo4j, GNN	Graph correctness and comparison to baseline
6	Qdrant, Hybrid/Corrective/Agentic RAG, MCP	Grounding, tool permissions, injection resistance and evaluations
7	Ethereum, Spark, Iceberg, scaling	Justified resource plan and chain/batch correctness


Phases 1–3 are proposed MVP; later phases are extensions. PostgreSQL and Next.js are candidates for MVP persistence and UI as justified. Security, guardrails, evaluation, DevOps, MLOps and LLMOps are introduced alongside relevant features, not deferred wholesale. Both developers must meet engineering and learning completion before advancing. Order may change by documented agreement.