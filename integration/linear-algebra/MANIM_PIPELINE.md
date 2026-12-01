# Анимации Manim

Сцены и готовые ролики привязаны к главам. Использован Cairo, Manim Community 0.22.1, формат публикации WebM (VP9), 854×480, 15 кадров/с.

| Сцена | Смысл |
| --- | --- |
| ModularInverse | Обратный к 2 по модулю 5 |
| FieldDimension | Координаты ℂ над двумя полями |
| PolynomialVectors | Сложение многочленов по коэффициентам |
| AffineLine | Сдвиг подпространства |
| VectorSum | Правило треугольника |
| SpanDimension | Изменение размерности оболочки |
| BasisCoordinates | Координаты одного вектора в двух базисах |
| Projection | Ядро и образ проекции |

## Пересборка на Fedora

Из корня репозитория установите системные зависимости и создайте виртуальную среду.

```bash
sudo dnf install python3-devel gcc cairo-devel pango-devel pkgconf-pkg-config ffmpeg-free
python3 -m venv .venv-manim
source .venv-manim/bin/activate
python -m pip install 'manim==0.22.1'
```

Сцены используют кириллический системный шрифт и `Text`. LaTeX для этих сцен не нужен. Для кодирования сборка FFmpeg должна включать `libvpx-vp9`.

```bash
manim -ql --disable_caching --media_dir media/linear-algebra \
  tools/linear-algebra/scenes.py \
  ModularInverse FieldDimension PolynomialVectors AffineLine \
  VectorSum SpanDimension BasisCoordinates Projection

for source in media/linear-algebra/videos/scenes/480p15/*.mp4; do
  name=$(basename "$source" .mp4)
  ffmpeg -hide_banner -loglevel error -y -i "$source" \
    -c:v libvpx-vp9 -crf 30 -b:v 0 -pix_fmt yuv420p -an \
    "docs/linear-algebra/videos/$name.webm"
done
```

Воспроизвести ролики можно на `docs/linear-algebra/animations.html`. Описания математического содержания доступны под каждым роликом.
