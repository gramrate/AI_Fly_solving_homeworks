---
name: "Coding Agent Workbench"
description: "Русское рабочее пространство агента: разделы, настройки и окно кода."
colors:
  bg: "#fff"
  sidebar: "#f3f5f8"
  surface: "#f7f8fa"
  hover: "#e9edf3"
  text: "#202634"
  muted: "#596579"
  line: "#dce2e9"
  accent: "#2458cf"
  accent-soft: "#e5edff"
  accent-text: "#1948b1"
  on-accent: "#fff"
  danger: "#b82c3b"
  code-bg: "#171e2b"
  code-text: "#e1e7f0"
  code-muted: "#b4bfd3"
  keyword: "#bbabff"
  string: "#a2d8b1"
  number: "#efbb85"
  comment: "#9eacc1"
  ring: "#3266dc"
  bg-dark: "#131820"
  sidebar-dark: "#191f2a"
  surface-dark: "#1b2330"
  hover-dark: "#263141"
  text-dark: "#e8edf5"
  muted-dark: "#a6b2c5"
  line-dark: "#333e50"
  accent-dark: "#4372e9"
  accent-soft-dark: "#263a62"
  accent-text-dark: "#b5caff"
  danger-dark: "#ff9ba5"
  ring-dark: "#88aaff"
typography:
  body:
    fontFamily: "system-ui, -apple-system, BlinkMacSystemFont, \"Segoe UI\", sans-serif"
    fontSize: "15px"
    lineHeight: 1.55
  message:
    fontFamily: "system-ui, -apple-system, BlinkMacSystemFont, \"Segoe UI\", sans-serif"
    fontSize: "15px"
    lineHeight: 1.75
  headline:
    fontFamily: "system-ui, -apple-system, BlinkMacSystemFont, \"Segoe UI\", sans-serif"
    fontSize: "26px"
    lineHeight: 1.25
    letterSpacing: "-0.025em"
  title:
    fontFamily: "system-ui, -apple-system, BlinkMacSystemFont, \"Segoe UI\", sans-serif"
    fontSize: "17px"
    lineHeight: 1.25
    letterSpacing: "-0.015em"
  button:
    fontFamily: "system-ui, -apple-system, BlinkMacSystemFont, \"Segoe UI\", sans-serif"
    fontSize: "14px"
    fontWeight: 550
  code:
    fontFamily: "ui-monospace, SFMono-Regular, Consolas, \"Liberation Mono\", monospace"
    fontSize: "13px"
    lineHeight: 1.7
rounded:
  inline: "4px"
  control: "8px"
  panel: "12px"
  dialog: "16px"
spacing:
  "4": "4px"
  "8": "8px"
  "12": "12px"
  "16": "16px"
  "20": "20px"
  "24": "24px"
  "32": "32px"
components:
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.control}"
    typography: "{typography.button}"
    padding: "9px 14px"
  button-secondary:
    backgroundColor: "{colors.bg}"
    textColor: "{colors.text}"
    rounded: "{rounded.control}"
    typography: "{typography.button}"
    padding: "9px 14px"
  button-quiet:
    backgroundColor: "transparent"
    textColor: "{colors.muted}"
    rounded: "{rounded.control}"
    typography: "{typography.button}"
    padding: "9px 14px"
  input:
    backgroundColor: "{colors.bg}"
    textColor: "{colors.text}"
    rounded: "{rounded.control}"
    padding: "11px 12px"
  navigation-active:
    backgroundColor: "{colors.accent-soft}"
    textColor: "{colors.accent-text}"
    rounded: "{rounded.control}"
    padding: "11px 12px"
  subnavigation-active:
    textColor: "{colors.accent-text}"
    padding: "12px 0"
  confirmation:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    rounded: "{rounded.panel}"
    padding: "20px"
  code-block:
    backgroundColor: "{colors.code-bg}"
    textColor: "{colors.code-text}"
    rounded: "{rounded.panel}"
    typography: "{typography.code}"
  button-new-replies:
    backgroundColor: "{colors.accent-soft}"
    textColor: "{colors.accent-text}"
    rounded: "{rounded.control}"
    typography: "{typography.button}"
    padding: "9px 14px"
  code-dialog:
    backgroundColor: "{colors.bg}"
    textColor: "{colors.text}"
    rounded: "{rounded.dialog}"
    padding: "24px"
    width: "min(960px, calc(100vw - 32px))"
---

# Design System: Coding Agent Workbench

## Overview

**Creative North Star: "Рабочий стол агента"**

Холодные нейтральные поверхности, синий акцент действия и графитовая область кода. Плотность задают компактные строки, тонкие разделители и свободное место вокруг содержимого.

Системный шрифт поддерживает русский интерфейс. Светлая и тёмная темы используют одинаковые роли цветов; код сохраняет свою палитру в обеих темах. Глубина обозначает наложение окна или мобильного меню.

**Key Characteristics:**

- Синий акцент выделяет главное действие и текущий раздел.
- Рабочие поверхности разделены границами; тени обозначают наложение.
- Код набран моноширинным шрифтом на графитовом фоне.

Источники: `agent/static/style.css`, `agent/static/index.html`, `agent/static/app.js`. Это описание реализованного интерфейса. Стратегия рабочей области хранится отдельно в `.impeccable/surfaces/workbench.md`.

## Colors

### Primary

Рабочий синий `accent` обозначает главное действие; `accent-soft` и `accent-text` выделяют текущую ссылку. `ring` задаёт контур клавиатурного фокуса. Для каждого из этих цветов есть вариант `-dark`.

### Neutral

`bg` — основная поверхность, `sidebar` — боковая панель, `surface` — вторичные блоки, `hover` — наведение. `text` и `muted` задают два уровня текста; `line` отделяет строки и области. Суффикс `-dark` в документации соответствует переопределению той же CSS-переменной при `data-theme="dark"`.

`code-bg`, `code-text` и `code-muted` сохраняются при смене темы. `keyword`, `string`, `number`, `comment` используются только для подсветки синтаксиса. `danger` обозначает текст ошибок. `on-accent` — текст главного действия в обеих темах. Палитра выше содержит существующие значения; дополнительные оттенки не генерируются.

## Typography

Основной текст и элементы управления используют системный стек из `typography`. Моноширинный стек предназначен для кода и JSON-конфигурации. Роли `body`, `message`, `headline`, `title`, `button`, `code` описывают текущую иерархию; размер текста сообщения совпадает с основным, межстрочный интервал больше.

Заголовок пустого чата крупнее заголовков разделов (30px на широком экране, 26px на мобильном). Подписи и вспомогательный текст используют 11–13px. Числовые отчёты используют `tabular-nums`. Названия разделов и действия пишутся по-русски без сплошных прописных букв.

## Layout

Оболочка занимает `100dvh`: боковая панель шириной 248px и гибкая рабочая область. При ширине до 1100px панель сужается до 220px. До 700px меню скрывается и открывается поверх содержимого; его ширина ограничена `min(300px, 85vw)`.

Шапка имеет минимальную высоту 73px, на мобильном — 65px. История чата и содержимое разделов прокручиваются внутри рабочей области. Чат центрируется по области текста 820px; контейнер ввода ограничен 884px с внутренними отступами. Сообщение пользователя занимает до 88% ширины, на мобильном — до 94%.

Основные отступы берутся из шкалы `spacing`. Страница настроек ограничена 1050px, секция формы — 660px. Подменю прокручивается горизонтально; таблицы имеют собственную область прокрутки. Окно кода ограничено высотой `calc(100dvh - 32px)`; на мобильном его ширина — `calc(100vw - 20px)`.

## Elevation & Depth

Постоянные поверхности плоские: их различают фон и граница (1px). Окно кода и выдвижное меню получают тень; значения сохранены в `extensions.shadows` sidecar. Затемнение под модальным окном отделяет его от рабочей области. Декоративных градиентов и размытия нет.

## Shapes

Радиусы `control`, `panel`, `dialog` различают поля и кнопки, блоки, крупные окна. Встроенный код использует `inline`. Сообщение пользователя имеет асимметричные углы `16px 16px 4px 16px`; это отдельный паттерн диалога. Контурные SVG-иконки наследуют цвет текста; обычный размер — 20px, толщина линии — 1.7.

## Components

### Buttons

Главная кнопка использует `accent` и `on-accent`; обычная — основную поверхность с границей; тихая — прозрачный фон и вторичный текст. Размеры и отступы приведены в токенах компонентов. Минимальная высота — 42px, на мобильном — 44px. Недоступная кнопка имеет `opacity: 0.48` и `cursor: not-allowed`.

Наведение меняет фон за 0.16s; главное действие затемняется через существующий `color-mix`. Клавиатурный фокус обозначен контуром 3px с отступом 3px. При `prefers-reduced-motion: reduce` переходы и плавная прокрутка отключаются.

### Inputs / Fields

Нативные поля имеют подписи, общую границу и основной фон. Составное поле сообщения использует радиус `dialog`, смену цвета границы при фокусе внутри и собственную панель действий. Ошибки отображаются текстом рядом с полем или в общей полосе, с `role="alert"`; результат сохранения — с `role="status"`.

### Navigation

Основное меню — вертикальные ссылки с контурными иконками. Текущий раздел выделен мягким синим фоном и `aria-current`. Подменю — горизонтальные ссылки с нижней линией текущего пункта (2px). Раздел и вкладка отражаются в URL; доступны переходы браузера назад и вперёд. На мобильном меню раскрывает кнопка с `aria-expanded`.

### Cards / Containers

Скиллы, отчёты и события оформлены строками с разделителями. Фоновая панель используется для запуска проверки и подтверждения действия; она сохраняет общий радиус `panel`. История диалогов размещена под основным меню, длинные названия ограничены двумя строками.

### Chat updates

После отправки сообщения чат следует за концом переписки. При обновлении он продолжает следовать, если пользователь находился менее чем в 64px от нижнего края. Если пользователь читает выше, позиция сохраняется и появляется кнопка «К новым сообщениям» между перепиской и полем ввода. Она использует `accent-soft` и `accent-text`; нажатие прокручивает чат вниз и скрывает кнопку. При самостоятельной прокрутке к концу кнопка также исчезает.

Высота сообщений рассчитывается без `content-visibility`, чтобы обновление не меняло позицию чтения из-за оценочной высоты блоков. Для строк событий `content-visibility: auto` сохранён.

### Code window

Блок кода содержит язык, копирование и открытие в нативном модальном окне. Просмотр и вставка используют одну оболочку: просмотр скрывает редактирование, вставка позволяет выбрать язык, добавить код в сообщение и форматировать JSON. Перенос строк переключается отдельно. Черновик вставки хранит код и язык отдельно от просмотра ответа: закрытие окна и просмотр чужого блока не заменяют черновик. Добавление кода в сообщение очищает его текст. После закрытия фокус возвращается к элементу, открывшему окно.

Редактор и предпросмотр используют палитру кода; длинный код прокручивается внутри. Ошибки форматирования остаются рядом с редактором. Поведение окна реализовано в `app.js`; статические примеры sidecar показывают оформление, а не заменяют его обработчики.

## Do's and Don'ts

### Do:

- Do Использовать семантические CSS-переменные для обеих тем.
- Do Сохранять видимый фокус, подписи полей и текстовые сообщения об ошибках.
- Do Использовать ссылки для разделов, кнопки для действий и нативный dialog для окна кода.
- Do Учитывать prefers-reduced-motion и сохранять читаемость длинного кода.

### Don't:

- Don't Подменять системный шрифт внешним веб-шрифтом.
- Don't Использовать моноширинный шрифт для обычного текста интерфейса.
- Don't Превращать рабочие списки в декоративную сетку карточек.
- Don't Передавать выбранное состояние или ошибку одним цветом без семантики и текста.
