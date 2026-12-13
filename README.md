FinCrime AI
A zero-budget, blockchain-powered financial crime intelligence and explainable investigation platform developed collaboratively by two engineering students.
Problem
Public blockchain transactions are observable, but identifying suspicious patterns and explaining risk signals across large transaction graphs is difficult. Risk indicators are not proof of criminal activity; sensitive conclusions require human review.
Current scope
Phase 0: repository, Python foundation, documentation, tests and CI. No application functionality is verified as implemented. See [PROGRESS.md](PROGRESS.md).
Planned architecture
Start with Bitcoin ingestion, normalized records, historical replay, baseline ML and an investigation API/UI. Incrementally introduce streaming, graph analytics, retrieval and operational controls. See [architecture](docs/architecture.md) and [roadmap](docs/roadmap.md).
Candidate real data sources
- Bitcoin Core JSON-RPC (local node when resources permit): https://bitcoincore.org/
- Esplora public Bitcoin API (subject to provider limits): https://github.com/Blockstream/esplora/blob/master/API.md
- Elliptic historical Bitcoin transaction dataset: https://www.kaggle.com/datasets/ellipticco/elliptic-data-set
- Ethereum JSON-RPC (future): https://ethereum.org/en/developers/docs/apis/json-rpc/
Availability, licenses, limits and provenance must be verified before use. Historical replay is not live ingestion. No fabricated records may be presented as real observations.
Preliminary setup (pending foundation verification)
Install Git and the Python version agreed by the team; install uv using official instructions. Clone the shared repository using its actual GitHub URL. From the repository root, once Developer A's foundation is merged, run uv sync and uv run pytest if those commands match the committed configuration. Review AGENTS.md and TEAM_WORKFLOW.md before editing. Never commit credentials. Docker and Node.js are introduced when required.
Status
All blockchain, streaming, ML, graph, RAG and application features are planned, not verified implementations.