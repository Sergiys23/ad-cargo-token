# Реєстр сторонніх ресурсів URBAN LIFE 3D

Усі сторонні ресурси, які входять до Android-збірки, мають відомий публічний дозвіл на використання. Файли завантажуються під час CI-збірки, перевіряються та отримують SHA-256 контрольні суми.

## Міські 3D-моделі: Low Poly City Kit

- Джерело: https://github.com/kayquer/kit-cidade-lowpoly
- Зафіксована версія: `4545073dfe82620e6ebaf4173121d79f39f48e3f`
- Кількість: 207 GLB-моделей у 18 категоріях.
- Ліцензія: CC0 1.0 Universal; комерційне використання дозволене, атрибуція необов'язкова.
- Ліцензійний файл копіюється з upstream-репозиторію в `app/src/main/assets/models/poltava/LICENSE-CC0-1.0.txt`.
- Каталог моделей: `models/poltava/catalogo.json`.
- Вихідний README вказує, що моделі мають до 1 500 трикутників, переважно до 150 KB, і використовують плоскі кольори без окремих текстур. Це оптимізована базова геометрія для щільного міського наповнення, а не photoreal hero assets.

Використання в сцені: житлові будинки, магазини, ринок, готель, АЗС, ресторан, адміністративні та громадські споруди, школа, лікарня, музей, бібліотека, парк, промислові об'єкти, автобусна інфраструктура, вуличні меблі, дорожні елементи, автомобілі, автобуси, службовий транспорт і зелені зони.

## PBR-матеріали: Poly Haven

Джерело: https://polyhaven.com/license. Poly Haven публікує моделі, текстури та HDRI під CC0; дозволяє комерційне використання й повторне розповсюдження.

| Матеріал | Використання | Карти | Роздільність | Сторінка |
|---|---|---|---:|---|
| Asphalt 03 | дороги й кільце Круглої площі | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/asphalt_03 |
| Cobblestone 01 | тротуари й частина доріжок | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/cobblestone_01 |
| Brick Wall 006 | історичні фасади | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/brick_wall_006 |
| Concrete | бетон і міські конструкції | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/concrete |
| Clay Roof Tiles 02 | дахи | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/clay_roof_tiles_02 |
| Plastered Wall | фасади житлових будинків | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/plastered_wall |
| Wood Planks | дерев'яні елементи біля Ворскли | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/wood_planks |
| Leafy Grass | ґрунт і газони | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/leafy_grass |
| Pavement 02 | пішохідні доріжки Корпусного саду | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/pavement_02 |
| Gravel | берегові стежки біля Ворскли | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/gravel |
| Painted Plaster Wall | пофарбовані фасади комерційних будівель | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/painted_plaster_wall |
| Wood Floor | дерев'яні поверхні та настили | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/wood_floor |
| Roof Tiles | старі черепичні дахи | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/roof_tiles |
| Rusty Metal | зношені промислові конструкції | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/rusty_metal |
| Concrete Floor 01 | бетонні майданчики та паркування | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/concrete_floor_01 |
| Grass Path 3 | ґрунтові стежки й переходи | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/grass_path_3 |
| Metal Plate | металеві вуличні та промислові деталі | diffuse, OpenGL normal, roughness | 2K | https://polyhaven.com/a/metal_plate |

## HDRI освітлення: Poly Haven

- Чотири 2K HDR environment maps: Kloppenheim 02, Kloppenheim 06, Urban Alley 01, Urban Street 01.
- Джерело: https://polyhaven.com/license, CC0.
- У сцені активний Urban Street 01 для image-based lighting через PMREM; інші HDRI залишені в локальній бібліотеці для зміни погоди та часу доби.
- HDRI-файли й контрольні суми перелічені в `hdr/hdri-manifest.json` та `ASSET_SHA256SUMS.txt`.

## Додаткова бібліотека міського середовища та природи

- Джерело: https://github.com/petroulacl/fps-buildings-env-kit
- Зафіксований upstream commit: `1dd8e932402deb82422920df2e7fd079391e55d3`.
- Ліцензійні твердження: upstream README описує зібрані ресурси як CC0 / Public Domain; окремі License.txt включаються для Kenney City Kit Suburban, Kenney Modular Buildings та Kenney City Kit Roads.
- Завантажуються лише GLB-файли з чотирьох каталогів: suburban buildings, modular building parts, city roads, Quaternius stylized vegetation.
- Повний перелік оригінальних шляхів, SHA-256 та розміри зберігаються у `models/extras/asset-manifest.json`.
- Файли ліцензій та README зберігаються в `models/extras/licenses/`.

Цей набір розширює міську геометрію, дорожню інфраструктуру, фасади, парк і зелені зони. Частина модульних деталей залишається у бібліотеці для наступних районів та інтер'єрів.

## Програмні ресурси

- Three.js 0.160.0: https://github.com/mrdoob/three.js, MIT License.
- GLTFLoader з тієї ж версії Three.js, локально адаптований для завантаження з Android assets; MIT License.
- Ліцензійні файли сторонніх пакетів і версії фіксуються в CI.

## Перевірка цілісності

- GLB перевіряються на magic header `glTF`, версію 2 та відповідність заявленої довжини фактичному розміру.
- Каталог має містити всі 207 файлів, інакше збірка зупиняється.
- SHA-256 суми зберігаються в `ASSET_SHA256SUMS.txt` усередині Android asset bundle.
- `tools/validate_assets.py` перевіряє код, відповідність Android HTML браузерній сцені, наявність asset pipeline та інтеграцію ресурсів.

## Важливе про якість

207-модельний набір дає ширину міського наповнення, але його low-poly геометрія сама по собі не робить гру фотореалістичною. Деталізація фасадів, інтер'єрів, головних пам'яток Полтави, персонажів, транспорту, освітлення та анімацій потребує окремих high-detail моделей і додаткових якісних текстур. Не видаємо базовий набір за готову AAA-графіку.
