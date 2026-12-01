<div align="center">

# Knowledge Studio

### Explore. Understand. Master.

Интерактивная образовательная энциклопедия по Data Science, математике, машинному обучению и искусственному интеллекту.

## [▶ Открыть Knowledge Studio](https://thesunlitman.github.io/Knowledge_Studio/)

**2 учебных модуля · 10 глав · Интерактивные лаборатории**

Без регистрации, установки программ и обязательной подписки.

[Каталог курсов](#курсы) · [Как учиться](#как-учиться) · [Предложить улучшение](https://github.com/TheSunlitMan/Knowledge_Studio/issues)

</div>

---

## Курсы

| Учебный модуль | Содержание | Перейти к обучению |
| :--- | :--- | :--- |
| **ML System Design** | Проектирование ML-систем, постановка задачи, исследования, Design Doc, функции потерь и метрики. 5 глав. | **[Открыть курс →](https://thesunlitman.github.io/Knowledge_Studio/ml-system-design/)** |
| **Exploratory Data Analysis (EDA)** | Berkeley Data 100, Polars, распределения, визуализация, группировки, пропуски, JOIN и реляционные данные. 5 глав. | **[Открыть курс →](https://thesunlitman.github.io/Knowledge_Studio/exploratory-data-analysis/)** |

### ML System Design

От бизнес-задачи до проектирования и оценки качества ML-систем.

1. Введение в ML System Design.
2. Постановка задачи.
3. Предварительное исследование.
4. Design Document.
5. Функции потерь и метрики.

**[Начать изучение ML System Design →](https://thesunlitman.github.io/Knowledge_Studio/ml-system-design/)**

### Exploratory Data Analysis

Исследовательский анализ данных по мотивам курса Berkeley Data 100 с примерами на Python, Polars и SQL.

1. Начало анализа — контекст, фильтрация, описательная статистика.
2. Распределения — гистограммы, boxplot, scatter plot, LOWESS.
3. Группировки — агрегации, квантили, взвешенные доли и пропуски.
4. Многомерный анализ — условные распределения и третья переменная.
5. Структура и связи — гранулярность, JOIN, ключи и Star Schema.

**Особая лаборатория:** California Population Explorer — интерактивная 2D/3D-карта плотности населения на основе данных US Census 2020, с геодезическими кольцами, пресетами камеры и связанной гистограммой расстояний до UC Berkeley. Исходная выборка включает 9 129 переписных участков; распределение внутри ячеек сетки является оценкой, а не прямым измерением.

**[Начать изучение EDA →](https://thesunlitman.github.io/Knowledge_Studio/exploratory-data-analysis/)**

---

## Как учиться

1. Откройте [главную страницу Knowledge Studio](https://thesunlitman.github.io/Knowledge_Studio/).
2. Выберите интересующий курс.
3. Изучайте главы, изменяйте параметры интерактивных примеров и проверяйте себя.
4. Возвращайтесь к материалам через встроенный поиск (`Ctrl+K`).

В зависимости от модуля доступны математические формулы, примеры кода, интерактивные лаборатории, справочные материалы, упражнения и отслеживание прогресса.

## Концепция

Knowledge Studio объединяет учебные конспекты, визуальные объяснения, технические справочники и интерактивные эксперименты. Цель — не только запоминать определения, но и понимать механизмы, исследуя их самостоятельно.

**Visual First · Learning by Doing · Local First**

## Дорожная карта

| Направление | Статус |
| :--- | :--- |
| ML System Design | Доступен, развивается |
| Exploratory Data Analysis | Доступен, развивается |
| Linear Algebra | Планируется |
| Probability & Statistics | Планируется |
| Python & Polars | Планируется |
| SQL & Databases | Планируется расширение |
| Deep Learning | Планируется |

## Локальное использование

Для чтения опубликованных HTML-справочников не нужен Python. Можно скачать репозиторий и открыть `docs/index.html` в браузере.

```bash
git clone https://github.com/TheSunlitMan/Knowledge_Studio.git
cd Knowledge_Studio
xdg-open docs/index.html
```

Либо запустить локальный HTTP-сервер:

```bash
python3 -m http.server 8080 --directory docs
```

Откройте [http://localhost:8080/](http://localhost:8080/).

<details>
<summary>Структура репозитория для разработчиков</summary>

```text
Knowledge_Studio/
├── docs/                         # Сайт GitHub Pages
│   ├── index.html                 # Каталог курсов
│   ├── ml-system-design/         # ML System Design
│   └── exploratory-data-analysis/ # EDA
├── notebooks/                    # Учебные ноутбуки
├── courses/                      # Материалы курсов
├── laboratories/                 # Эксперименты
├── assets/                       # Ресурсы
├── integration/                  # Отчёты интеграции и аудита
├── tools/                        # Инструменты подготовки материалов
└── tests/                        # Проверки
```

Сайт публикуется через GitHub Pages из `main/docs`. Для инструментов генерации и обновления отдельных лабораторий могут требоваться дополнительные Python-библиотеки.

</details>

## Участие в проекте

Нашли ошибку, хотите предложить новую визуализацию или добавить учебные материалы? Создайте [Issue](https://github.com/TheSunlitMan/Knowledge_Studio/issues) или Pull Request.

## Источники и авторство

- EDA: [Berkeley Data 100](https://ds100.org/course-notes/), [версия с Polars](https://github.com/DS-100/course-notes-polars).
- Географическая лаборатория: [US Census TIGERweb](https://tigerweb.geo.census.gov/arcgis/rest/services/), Census 2020.
- ML System Design: исходные учебные материалы и ссылки на авторов внутри справочника.

Проект развивается. Учебные материалы третьих лиц сохраняют условия лицензирования своих источников; наличие материала в репозитории само по себе не означает разрешения на его дальнейшее распространение.

---

<div align="center">

**[Вернуться к каталогу курсов ↑](https://thesunlitman.github.io/Knowledge_Studio/)**

Open Knowledge · Interactive Learning · Local First

</div>
