# Shorts sound library

A release-based, read-only audio library for the shorts-bot editor. The initial catalogue contains CC0 source recordings and references to film-only selections. The latter are never packed. Private imports, voices and local paths do not belong in this repository.

## Access

The catalogue release supplies SQLite FTS5 metadata and the vectors for semantic search. The editor pins hashes in its catalogue lock. Each source release holds an uncompressed tar. A member is the byte range [offset, offset + length) checked against its own SHA-256. A server returning a full response must pass the pack digest before any bytes are used. The initial pack budget is 195 MB.

## Bulk intake

The workflow `Sound intake` adds free sounds by itself, by hand or every night. It runs the code of the [main project](https://github.com/DioEnterRight/shorts-bot/tree/main/tools/sounds) at the fixed commit named in the workflow.

- Each release holds packs of one source (`fsd50k`, `archive`, `packs`, `music`, `music-fma`). A pack is three files: the tar, the listening vectors (`.npy`) and a receipt (`.receipt.json`). The receipt comes last and marks the pack as finished.
- A receipt lists every stored sound with its author, source page, licence, the evidence for the licence, digests, byte range and quality numbers. It also lists every refused clip with the reason.
- Only CC0, public domain by the author or a US agency, and CC BY are accepted, clip by clip. CC BY sounds carry a ready credit line. Everything else is refused by code.
- Music and Indian sounds come from the lists in `ingest/lists`. Only rows marked `store` can be packed, only from the exact lists that a person checked (pinned by SHA-256), and only when the source still states the same licence.
- Every site is asked only as its robots.txt allows, with the pause it asks for. OpenGameArt, the ccMixter API and the Wikimedia Commons API are closed to robots and are not used.
- `progress.json` is made from the receipts. A stopped run goes on where it was.
- Catalogues are published as `catalogue-v2.<run>`. The sounds of `catalogue-v1` keep their ids, rows and vectors.

FSD50K is by Eduardo Fonseca, Xavier Favory, Jordi Pons, Frederic Font and Xavier Serra, [Zenodo 4060432](https://zenodo.org/records/4060432), CC BY 4.0. Only its CC0 clips are stored here. Its labels are used as search words.

## Provenance

- [Kenney](https://kenney.nl/assets/category:Audio) released the impact, interface, digital, UI and RPG effects under CC0. The importer checks individual OGG digests against a [pinned catalogue](https://github.com/Robj1925/free-sfx-library/tree/813cc8a0956de622a273504a2d173e1462894e3b).
- The other initial recordings come from the public [project manifest](https://github.com/DioEnterRight/shorts-bot/blob/0e0467a/.claude/skills/animated-shorts-kit/library/SOUND_LICENCES.md), with a source page and author for each file. The original audio remains in its published Opus format.

The public pack builder takes an explicit allowlist. A new source must be cleared by a person before the nightly run may use it. No voice model, private recordings or credentials are required to search or download published packs.
