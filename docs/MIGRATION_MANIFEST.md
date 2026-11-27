# Local migration package

The final versioned release and migration share a source allowlist. The private registration worksheet stays in the founder workspace. Use `python -m scripts.verify_release` for the versioned release, external checksum, clean-extraction run and verification receipt.

Run `python -m scripts.package_portable` from the original root. The program selects project source, optional target-stack files, synthetic fixtures, tests, dependency pins, technical/commercial documentation and sanitized evidence. It writes local-data/validtrace-migration.zip and a sibling checksum. ZIP payload entries are listed with SHA-256 and byte length in INVENTORY.json inside the ZIP. The builder rereads every entry and checks the exact member set before returning.

The allowlist excludes SQLite data, browser profiles, private downloads, local caches, the wheelhouse, virtual environments, credentials and Git metadata. Only approved synthetic browser evidence is eligible. A new personal or cloud workspace must permit file creation and Git metadata writes. Use Python 3.10+ with SQLite and a loopback-capable browser. Verify the archive checksum and internal inventory before use, then run the regression suite and frozen benchmark. Native dependencies are optional.

Create truthful commits from the migration date using the founder's authorized Git identity. The ZIP preserves evidence, not historical commits. Verify competition requirements before submission. External transfer, remote creation, licensing and publication require separate authorization.
