## Build exclusions for standalone distribution (does not alter game logic)
init python:
    # Standard junk
    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('**/*.rpyc', None)
    build.classify('**/*.rpymc', None)

    # Old backups and working folders
    build.classify('backup_v2/**', None)
    build.classify('backup_v3/**', None)
    build.classify('orig/**', None)
    build.classify('work_proc/**', None)
    build.classify('work_refs/**', None)

    # Docs and meta (not needed in the game build)
    build.classify('README.md', None)
    build.classify('.gitignore', None)
    build.classify('CHANGELOG*.md', None)
    build.classify('docs/**', None)
    build.classify('.github/**', None)

    # Old pure_pavlovsk modules — replaced by optimized 4-file structure
    # Keep only: pavlovsk_core.rpy, pavlovsk_18plus.rpy, pavlovsk_locations.rpy, pavlovsk_parents.rpy
    build.classify('game/pure_pavlovsk_*.rpy', None)
    build.classify('game/pavlovsk_18plus_entry.rpy', None)
    build.classify('game/pavlovsk_index.rpy', None)
