# Game Asset Licenses

The Android build downloads and bundles the following real, used game textures from Poly Haven. The source page declares each asset CC0; redistribution and commercial use are permitted.

| Asset | Use in game | Resolution | License | Source |
|---|---|---:|---|---|
| Asphalt 03 | Main roads and the Round Square ring road; diffuse, OpenGL normal and roughness maps | 2K | CC0 1.0 | https://polyhaven.com/a/asphalt_03 |
| Cobblestone 01 | Sidewalks and paths in Korpusnyi Garden; diffuse, OpenGL normal and roughness maps | 2K | CC0 1.0 | https://polyhaven.com/a/cobblestone_01 |

Files are fetched from Poly Haven's official download host by `tools/download_assets.sh` during the Android CI build. `ASSET_SHA256SUMS.txt` is generated inside the APK asset tree at build time to record the exact downloaded bytes. These are not placeholder or padding files: the scene maps each material to visible road and paving surfaces.

Poly Haven license: https://polyhaven.com/license
CC0 1.0 legal text: https://creativecommons.org/publicdomain/zero/1.0/

| Low-poly City - Car | Moving city traffic | GLB, 45 KB source listing | CC0 | https://www.innerscene.com/tools/library/3d-parts/low-poly-city-car-6f062e21 |
| Low-poly City - Bus | Moving city bus traffic | GLB, 56 KB source listing | CC0 | https://www.innerscene.com/tools/library/3d-parts/low-poly-city-bus-49c04273 |

The vehicle meshes are loaded with Three.js GLTFLoader. Android uses locally bundled GLB models; procedural vehicles remain as a fallback if a model fails to load. The GLTFLoader build is pinned to Three.js 0.160.0 and patched to resolve the bundled local Three.js module.

| Low-poly City - Bench | Korpusnyi Garden seating | GLB, 20 KB source listing | CC0 | https://www.innerscene.com/tools/library/3d-parts/low-poly-city-bench-5709bcd8 |
| Low-poly City - Hydrant | Street-side fire hydrants | GLB, 18 KB source listing | CC0 | https://www.innerscene.com/tools/library/3d-parts/low-poly-city-hydrant-f8c0a817 |
| Low-poly City - Bin | Public waste bins | GLB, 9 KB source listing | CC0 | https://www.innerscene.com/tools/library/3d-parts/low-poly-city-bin-12f8624d |
| Low-poly City - Apartment building low | Residential district building | GLB, 20 KB source listing | CC0 | https://www.innerscene.com/tools/library/3d-parts/low-poly-city-apartment-building-low-24631848 |
| Low-poly City - Office building low | Office district building | GLB, 22 KB source listing | CC0 | https://www.innerscene.com/tools/library/3d-parts/low-poly-city-office-building-low-fdbb611c |
| Low-poly Character - Casual female walking static | Pedestrian near the central streets | GLB, 82 KB source listing | CC0 | https://www.innerscene.com/tools/library/3d-parts/low-poly-character-casual-female-walking-static-befaef7b |

These models are placed only in the Android scene at their real approximate dimensions; the existing procedural geometry remains the fallback if a file fails to load. Each downloaded GLB is checked for the glTF 2.0 binary header and declared file length before APK packaging.

| Low-poly City - Bus stop | City bus stop pole and timetable | GLB, CC0 | https://www.innerscene.com/tools/library/3d-parts/low-poly-city-bus-stop-9362e786 |
| Low-poly City - Traffic light | Traffic-controlled intersections | GLB, CC0 | https://www.innerscene.com/tools/library/3d-parts/low-poly-city-traffic-light-94ebd054 |
| Low-poly City - Tree | Park and street trees | GLB, CC0 | https://www.innerscene.com/tools/library/3d-parts/low-poly-city-tree-80877d8e |
| Low-poly City - Street lamp | Street lighting | GLB, CC0 | https://www.innerscene.com/tools/library/3d-parts/low-poly-city-street-lamp-f1b98623 |
| Studio apartment 30 m2, furnished | Player home interior: kitchen, bathroom, bed, sofa and dining area | GLB, listed 807 KB, CC0 | https://www.innerscene.com/tools/library/3d-parts/studio-apartment-30-m2-furnished-f79ca82c |
| Bus shelter | Covered public-transport stop with seating and timetable | GLB, listed 2.1 MB, CC0 | https://www.innerscene.com/tools/library/3d-parts/bus-shelter-90077332 |

| Brick Wall 006 | Classic façades around Round Square and local shopfront | 2K diffuse, OpenGL normal and roughness maps | CC0 | https://polyhaven.com/a/brick_wall_006 |
| Concrete | Residential and office building façades | 2K diffuse, OpenGL normal and roughness maps | CC0 | https://polyhaven.com/a/concrete |
| Clay Roof Tiles 02 | Sloped roofs of the historic buildings | 2K diffuse, OpenGL normal and roughness maps | CC0 | https://polyhaven.com/a/clay_roof_tiles_02 |



The three field recordings are generic European ambience recordings, not recordings made in Poltava. The game crossfades the garden recording near Korpusnyi Garden and road ambience farther away. Footsteps are played on concrete, grass and carpet surfaces when sound is enabled. Audio is muted by default until the player taps the sound control.

## Curated city kit: 36 GLB assets

Source repository: https://github.com/kayquer/kit-cidade-lowpoly

The source README identifies the pack as 207 binary glTF models under CC0 1.0, commercial reuse permitted, attribution optional. The Android build downloads a curated 36-model subset, verifies each GLB v2 header and file length, and stores SHA-256 hashes. The scene uses the selected files as visible placements across residential blocks, civic buildings, commerce, streets, parks, transit stops and parked service vehicles. Brazilian-only vegetation and wildlife are excluded from the Poltava map.

Selected categories and in-game use:
- Commerce: open-air market, hotel, corner shop, grocery market, fuel station and restaurant.
- Public buildings: school, hospital, main church, museum, city administration and library.
- Housing: detached houses, paired houses, apartment blocks and a residential complex.
- Street furniture: benches, bins, recycling bins, bus stops, stop signs, streetlights and traffic signals.
- Roads and public realm: pedestrian crossings, cycleway, bridge, landscaped avenue, linear park and eco-park.
- Parked vehicles: ambulance, waste truck, taxi and city bus.

License: CC0 1.0 Universal, from the upstream repository's LICENSE file. The original pack contains flat-colour low-poly assets and does not include photographic material.

The ambient soundscape and footsteps are generated locally with Web Audio, so no external recordings or sound files are required. The system creates traffic wash, a quiet city bed, bird-like chirps near Korpusnyi Garden, and differentiated step impacts for concrete, grass and carpet. All sounds remain muted until enabled by the player. This is procedural audio, not a field recording from Poltava.
