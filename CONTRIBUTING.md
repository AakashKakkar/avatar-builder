# Contributing

Thanks for helping improve Avatar Builder.

## Development

1. Fork and clone the repository.
2. Create a focused branch.
3. Run `python3 dev_server.py`.
4. Make the smallest coherent change.
5. Run all validation commands.
6. Open a pull request using the repository template.

## Required checks

```bash
python3 -m unittest discover -s tests
python3 scripts/check_assets.py
python3 -m compileall -q avatar avatar_app api
```

## Pull-request expectations

- Explain what changed and why.
- Include screenshots for visual changes.
- Add tests for renderer or validation behavior.
- Document new API fields or categories.
- Confirm that you have the right to contribute any new artwork.
- Do not commit generated downloads, credentials, `.vercel/`, or local caches.

## Artwork

Contributed SVGs must be original work, properly licensed for MIT redistribution, or accompanied by explicit permission. Include attribution in `THIRD_PARTY_NOTICES.md` when required.

## Reporting issues

Use the bug template and include:

- the selected part IDs or copied avatar JSON;
- browser and operating system for frontend issues;
- a minimal API request for renderer issues;
- screenshots when the issue is visual.
