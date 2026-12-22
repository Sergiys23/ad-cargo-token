# Urban Life 3D architecture

The repository intentionally uses several languages with clear responsibilities:

- **JavaScript + Three.js**: current playable 3D renderer, input, camera and HUD.
- **TypeScript**: typed gameplay domain and systems (economy, time, player state). These modules are the foundation for migrating the prototype logic out of the single HTML file.
- **GLSL**: GPU shader experiments for environment lighting and day/night visuals.
- **Python**: repository and asset validation tooling.
- **Kotlin (planned)**: native Android wrapper only when a native package is justified. The current Android delivery is an installable PWA, not a compiled APK.

No source files from other repositories are copied into this project. Existing repositories remain untouched; only the dedicated `urban-life-3d` branch is used.