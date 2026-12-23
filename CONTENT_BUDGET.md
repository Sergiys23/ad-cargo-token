# URBAN LIFE 3D — контентний бюджет APK

## Ціль релізу
- Цільовий розмір універсального debug APK: **250–300 MiB** (вимірюється фактичним артефактом).
- Жорсткий мінімум для повноцінного контентного релізу: **150 MiB**.
- Розмір не збільшується дублями, випадковими файлами, порожніми архівами або тестовими даними.
- Основний контент має бути доступний офлайн після встановлення.

## План розподілу бюджету

| Категорія | Плановий бюджет | Що входить |
|---|---:|---|
| Міський світ | 55–70 MiB | модульні будинки, фасади, дороги, тротуари, двори, освітлення |
| Інтер'єри | 25–35 MiB | квартира, магазин, офіс, кафе, майстерня та інтерактивні предмети |
| Персонажі й одяг | 20–30 MiB | NPC, мешканці, робочий одяг, варіанти зовнішності |
| Транспорт | 20–30 MiB | легкові авто, службовий транспорт, трафік, звуки двигунів |
| Матеріали й текстури | 45–55 MiB | PBR набори, атласи, поверхні, декалі, оптимізовані mipmaps |
| Анімації та VFX | 10–15 MiB | ходьба, робота, взаємодія, погода, частинки |
| Звук | 20–25 MiB | міський ambience, кроки, транспорт, UI, музичні теми |
| Локації та додаткові активності | 25–35 MiB | парк, промзона, житловий квартал, додаткові завдання |
| Рушій і програмні ресурси | 5–10 MiB | Three.js, шейдери, UI, локальні системи |
| **Разом** | **225–305 MiB** | фінальний таргет 250–300 MiB після оптимізації |

Це бюджет планування, а не заява про вже наявні в APK ресурси. Фактичні цифри фіксуються після кожної збірки.

## Пріоритети реалізації
1. Зробити локальне завантаження всіх бібліотек та основного контенту. Інтернет не повинен бути потрібен для запуску базової гри.
2. Створити модульний міський набір: дороги, перехрестя, тротуари, фасади, дерева, ліхтарі та міські дрібниці.
3. Додати кілька повноцінних інтер'єрів із точками взаємодії.
4. Додати персонажів, анімації, транспорт і звукове середовище.
5. Додати нові райони й ігрові активності, а не просто збільшувати текстури.
6. Після кожної збірки зберігати звіт: загальний APK size, найбільші assets, кількість моделей/текстур/аудіофайлів.

## Технічні правила
- Для мобільних пристроїв використовувати LOD, texture atlases, instancing, стиснення текстур і аудіо.
- Великі текстури застосовувати там, де гравець реально їх бачить зблизька.
- Повторювані об'єкти інстансувати, а не копіювати геометрію.
- Не завантажувати однаковий контент у кількох форматах у фінальний APK.
- Перевіряти запуск на Android без мережі.
- Окремо перевіряти FPS, пам'ять і час першого завантаження.

## Джерела стороннього контенту та ліцензії
- Kenney City Kit (Roads): https://kenney-assets.itch.io/city-kit-roads — сторінка вказує CC0 1.0 Universal.
- Kenney City Kit (Suburban): https://kenney-assets.itch.io/city-kit-suburban — сторінка вказує CC0 1.0 Universal.
- Poly Haven: https://polyhaven.com/license — бібліотека вказує CC0 для моделей, текстур та HDRI.

Перед включенням кожного набору зберігати джерело, назву, версію та ліцензію в asset manifest. Не включати невідомі або сумнівні за правами файли.

## Поточний статус

- Original Poltava GLB city kit: 207 pinned CC0 models (12.0 MB source geometry).
- Extended CC0 library: 288+ GLB models across suburban architecture, modular buildings, roads and stylized vegetation; downloaded from a pinned upstream commit.
- The scene uses 21 varied suburban buildings, 6 street lamps, crossings, traffic cones and signage.
- Park / riverbank dressing includes multiple tree silhouettes, pines, twisted trees, bushes, ferns, flowers, rocks and tall grass.
- PBR library: 17 material sets / 51 JPEG maps at 2K.
- Pedestrians: 8 articulated civilian NPCs with simple walking routes and varied jacket colours.
- Physics: city-building collision bounds, moving-traffic collision response, sub-stepped movement and camera obstacle avoidance.
- Shared GLTF model cache prevents repeated downloads/decodes for repeated placements.
- Previous verified APK before extended CC0 library: 103.87 MB. New package size is pending a successful build.
- 150 MiB minimum and 250–300 MiB target remain goals, not yet verified. No padding files are permitted.

