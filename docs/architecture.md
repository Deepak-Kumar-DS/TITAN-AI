# Architecture decisions

1. A modular monolith keeps local setup simple while separating API, data access and model inference.
2. Synthetic CSV data makes the project reproducible and safe to publish.
3. A sklearn pipeline keeps preprocessing coupled to the estimator and avoids train/serve transformation drift.
4. The demo exposes a single scoring endpoint and summary endpoint; asynchronous streaming and event queues are future scale-out work.
5. The web console uses a restrained operations-console visual system rather than a generic admin template.
