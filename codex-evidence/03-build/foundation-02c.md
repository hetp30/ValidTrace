# Foundation | 26 November 2026

Created SQLite persistence and project/health API, loopback HTTP runner, FastAPI adapter, static workspace dashboard, Next.js shell, design tokens and reusable setup/install/download/offline/test scripts. The existing repo has no accessible Git metadata; git init -b main again returned permission denied. No SHA or publication.

scripts/dev.py test-foundation initially ran four HTTP tests with three cleanup errors. Windows refused to remove a temporary SQLite file because schema initialization left its connection open. Added explicit closing, then reran the same tests successfully. GET / and GET /api/health returned 200. A real project POST returned 201 and the record survived server restart. Invalid JSON shape, large body, foreign origin/host and wrong media type returned 422/413/403/403/415. Analysis returned 503. Four tests passed after the frontend origin setting was applied. compileall succeeded for backend and scripts. Two Chrome headless DOM checks exited 2147483651 without rendering verified content. Browser-level UX and keyboard checks remain open.

Node 22.22.1 executed from the installed Cursor helper. npm was unavailable on PATH and npm-cli.js was not located in searched Cursor/roaming package directories. Docker CLI reported its Desktop engine pipe missing. Next.js build, production lockfile and Docker integration remain pending. The tested standard-library HTTP preview uses the same application as the FastAPI mount.

FastAPI/Uvicorn and dependencies downloaded and installed offline. pip check passed. Import of backend.asgi failed with an Application Control error for _pydantic_core. The shared HTTP logic was exercised through the standard-library server only. Installed versions are recorded in the Windows lockfile.
