# Shorts sound library

A release-based, read-only audio library for the shorts-bot editor. The initial catalogue contains CC0 source recordings and references to film-only selections. The latter are never packed. Private imports, voices and local paths do not belong in this repository.

## Access

The catalogue release supplies SQLite FTS5 metadata and the vectors for semantic search. The editor pins hashes in its catalogue lock. Each source release holds an uncompressed tar. A member is the byte range [offset, offset + length) checked against its own SHA-256. A server returning a full response must pass the pack digest before any bytes are used. The initial pack budget is 195 MB.

## Provenance

- [Kenney](https://kenney.nl/assets/category:Audio) released the impact, interface, digital, UI and RPG effects under CC0. The importer checks individual OGG digests against a [pinned catalogue](https://github.com/Robj1925/free-sfx-library/tree/813cc8a0956de622a273504a2d173e1462894e3b).
- The other initial recordings come from the public [project manifest](https://github.com/DioEnterRight/shorts-bot/blob/0e0467a/.claude/skills/animated-shorts-kit/library/SOUND_LICENCES.md), with a source page and author for each file. The original audio remains in its published Opus format.

The public pack builder takes an explicit allowlist. Nightly discovery produces candidates only. A new source must clear individual provenance checks before promotion. No voice model, private recordings or credentials are required to search or download published packs.
