# Game Asset Licenses

The Android build downloads and bundles the following real, used game textures from Poly Haven. The source page declares each asset CC0; redistribution and commercial use are permitted.

| Asset | Use in game | Resolution | License | Source |
|---|---|---:|---|---|
| Asphalt 03 | Main roads and the Round Square ring road; diffuse, OpenGL normal and roughness maps | 2K | CC0 1.0 | https://polyhaven.com/a/asphalt_03 |
| Cobblestone 01 | Sidewalks and paths in Korpusnyi Garden; diffuse, OpenGL normal and roughness maps | 2K | CC0 1.0 | https://polyhaven.com/a/cobblestone_01 |

Files are fetched from Poly Haven's official download host by `tools/download_assets.sh` during the Android CI build. `TEXTURE_SHA256SUMS.txt` is generated inside the APK asset tree at build time to record the exact downloaded bytes. These are not placeholder or padding files: the scene maps each material to visible road and paving surfaces.

Poly Haven license: https://polyhaven.com/license
CC0 1.0 legal text: https://creativecommons.org/publicdomain/zero/1.0/

| Low-poly City - Car | Moving city traffic | GLB, 45 KB source listing | CC0 | https://www.innerscene.com/tools/library/3d-parts/low-poly-city-car-6f062e21 |
| Low-poly City - Bus | Moving city bus traffic | GLB, 56 KB source listing | CC0 | https://www.innerscene.com/tools/library/3d-parts/low-poly-city-bus-49c04273 |

The vehicle meshes are loaded with Three.js GLTFLoader. Android uses locally bundled GLB models; procedural vehicles remain as a fallback if a model fails to load. The GLTFLoader build is pinned to Three.js 0.160.0 and patched to resolve the bundled local Three.js module.
