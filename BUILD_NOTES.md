# Build Optimization Notes

## Optimized Pavlovsk structure (use these 4 files only)
- `game/pavlovsk_core.rpy` — entry point `pavlovsk_main`
- `game/pavlovsk_18plus.rpy` — 18+ module
- `game/pavlovsk_locations.rpy` — locations + events + finish
- `game/pavlovsk_parents.rpy` — parents home

## Excluded from distribution build
All old `game/pure_pavlovsk_*.rpy` and helper entry files are excluded via `game/build_options.rpy`.
They remain in the repo for reference but are not packed into the final game.

## Build commands
- Local: open project in Ren'Py SDK 8.3+ → Launch Project
- CI: GitHub Actions on tag `v*` or manual workflow_dispatch builds win/linux packages
- Packages are uploaded as artifacts and (on tags) published as GitHub Releases

Moscow content is untouched. Visuals use modular_v3 + [IMG:] placeholders.
