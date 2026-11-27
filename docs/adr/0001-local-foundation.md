# Local single-workspace foundation

Use SQLite and local HTTP because the initial workflow has one trusted reviewer workspace and must operate offline. UUID project IDs survive export and database restart. Use a small storage layer shared by the FastAPI adapter and the local preview transport. Keep solver loading outside health and project management. A missing dependency or incomplete engine yields 503. Reconsider a hosted database and tenant isolation only when an actual customer requires them.

The standard-library HTTP transport enables local checks while dependencies are restricted. The Next.js and FastAPI target stack still requires separate integration verification. This decision permits independent work under Instruction 02-C.
