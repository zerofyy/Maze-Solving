# TODO
- Try out different iteration patterns for paths during maze generation.
- Add more algorithms.

# Notes & Ideas
- ...

# Latest Changes
Bug fixes to Display and multithreaded algorithms.

- Fixed the `cleanup()` function in `BaseAlgorithmThreaded` trying to join the main thread.
- Fixed `Display` raising an `IndexError` in rare cases.
- Fixed `Display` printing empty lines when both text and maze visuals are disabled.
- Added missing arguments to `WallHuggerThreaded`'s `setup()` function doc-string.
- Potentially fixed `WallHuggerThreaded` setting its current position to None in rare cases.