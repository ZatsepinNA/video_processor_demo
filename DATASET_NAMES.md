# Формат имен датасетов для демо-проекта

## Как указать датасеты

В форме **Publish** нужно указать **имена датасетов** (не ссылки!), которые уже существуют на Hugging Face.

## Формат

Просто имя репозитория в формате: `username/dataset-name` или `org/dataset-name`

### Примеры:

✅ **Правильно:**
- `myusername/video-dataset-task01`
- `myusername/video-dataset-task02`
- `moscow-university/video-annotations`
- `research-team/classroom-videos`

❌ **Неправильно (не используй ссылки):**
- `https://huggingface.co/datasets/username/dataset-name`
- `https://huggingface.co/datasets/username/dataset-name/tree/main`

## Где взять имя датасета?

1. Открой датасет на Hugging Face
2. Посмотри в URL: `https://huggingface.co/datasets/username/dataset-name`
3. Возьми часть после `/datasets/` - это и есть имя: `username/dataset-name`

## Пример для демо

Если у тебя есть два датасета:
- `https://huggingface.co/datasets/john/video-dataset-1`
- `https://huggingface.co/datasets/john/video-dataset-2`

То в форме укажи:
- **Dataset Name 1:** `john/video-dataset-1`
- **Dataset Name 2:** `john/video-dataset-2`

## Важно

- ✅ Датасеты должны **уже существовать** на Hugging Face
- ✅ У тебя должен быть **доступ** к этим датасетам (публичные или с правами записи)
- ✅ Токен должен иметь **write** права для обновления датасетов
- ✅ Указывай только **имя**, без `https://` и без `/tree/main`

## Что происходит при Publish

1. Система загружает датасет 1 с HF по имени
2. Система загружает датасет 2 с HF по имени
3. Оба датасета обновляются (перезаливаются обратно на HF)

Это создает эффект "обновления" датасетов, хотя на самом деле они просто перезаливаются.




