# Linear Algebra Studio v0.1.0

Для чтения откройте `docs/index.html` и выберите **Linear Algebra**. Можно сразу открыть `docs/linear-algebra/index.html`. Теория, лаборатории и ролики работают без установки библиотек.

В разделе «Задачи» выберите свои `problem_set_1.pdf` и `problem_set_2.pdf`. Листы загружаются в просмотр после выбора файла. Каждая группа задач ссылается на соответствующие главы.

## Интеграция

Поставка основана на коммите `00927cd2562a1ab0ca605665a07474f5490f5b42`. Если вы распаковали архив, `source/` содержит готовый снимок сайта. Для применения изменений к своей копии репозитория выполните из её корня:

```bash
git switch -c linear-algebra-foundations
git am /путь/к/архиву/linear-algebra-foundations.patch
```

Для проверки HTTP запустите `python3 -m http.server 8080 --directory docs` и откройте `http://127.0.0.1:8080/`. После слияния используйте текущий источник GitHub Pages `main /docs`. Относительные ссылки работают в подкаталоге репозитория.

[Аудит источников](SOURCE_AUDIT.md) · [Приёмка](ACCEPTANCE.md) · [Результаты тестирования](TEST_REPORT.md) · [Сцены Manim](MANIM_PIPELINE.md)
