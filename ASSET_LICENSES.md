# Game Asset Licenses

The Android build downloads and bundles the following real, used game textures from Poly Haven. The source page declares each asset CC0; redistribution and commercial use are permitted.

| Asset | Use in game | Resolution | License | Source |
|---|---|---:|---|---|
| Asphalt 03 | Main roads and the Round Square ring road; diffuse, OpenGL normal and roughness maps | 2K | CC0 1.0 | https://polyhaven.com/a/asphalt_03 |
| Cobblestone 01 | Sidewalks and paths in Korpusnyi Garden; diffuse, OpenGL normal and roughness maps | 2K | CC0 1.0 | https://polyhaven.com/a/cobblestone_01 |

Files are fetched from Poly Haven's official download host by `tools/download_assets.sh` during the Android CI build. `TEXTURE_SHA256SUMS.txt` is generated inside the APK asset tree at build time to record the exact downloaded bytes. These are not placeholder or padding files: the scene maps each material to visible road and paving surfaces.

Poly Haven license: https://polyhaven.com/license
CC0 1.0 legal text: https://creativecommons.org/publicdomain/zero/1.0/
