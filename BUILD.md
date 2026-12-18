# Building Drop Logger

Use Windows x64, MSVC C++20 with the Windows SDK, CMake 3.29 or newer,
Ninja, and Python 3. The release was checked with Visual Studio 2026,
MSVC 19.51, CMake 4.3.0, Ninja 1.13.2, and Python 3.13.

Official PluginSDK 0.5.0 / ABI 5 is redistributed under `third_party/PluginSDK`,
at immutable revision `8d6bf3633554800f0f870d9ae84fc1935ce223a3`. Configuration verifies its complete
SHA-256 inventory. No network, Git checkout, local SDK cache, private capture,
game installation, or saved game is required for the normal build.

From an x64 Visual Studio Developer Command Prompt in this source folder:

```
cmake --preset windows-x64-release
cmake --build --preset windows-x64-release
ctest --preset windows-x64-release
cpack --preset windows-x64-release
```

Build, generated headers and staging stay outside source. `VERSION` supplies
the CMake, loader, Windows and package version. CMake install/CPack rules
produce the runtime ZIP and complete source ZIP. The default configuration is
embedded; do not install source TOML templates over existing user settings.

There is no retained automated runtime test suite. Native hooks fail closed on unvalidated bytes. The SDK migration needs user-run offline observation checks; historical 1.0.1 game-test results are not a new 1.0.2 acceptance test.
