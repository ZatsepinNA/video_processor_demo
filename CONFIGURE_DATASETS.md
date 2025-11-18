# Настройка датасетов для демо

## Как указать имена датасетов

Имена датасетов нужно указать в файле `app/config.py` или через переменные окружения.

### Способ 1: Через переменные окружения (рекомендуется)

Создай файл `.env` в корне проекта или установи переменные окружения:

```bash
DEMO_DATASET_1=username/dataset-name-1
DEMO_DATASET_2=username/dataset-name-2
```

### Способ 2: Прямо в config.py

Открой `app/config.py` и измени строки:

```python
DEMO_DATASET_1 = os.environ.get("DEMO_DATASET_1", "username/dataset-name-1")
DEMO_DATASET_2 = os.environ.get("DEMO_DATASET_2", "username/dataset-name-2")
```

Замени `"username/dataset-name-1"` и `"username/dataset-name-2"` на реальные имена.

## Формат имен

Просто имя репозитория: `username/dataset-name`

**Примеры:**
- `john/video-dataset-task01`
- `moscow-university/classroom-videos`
- `research-team/annotations-2024`

## Важно

- ✅ Датасеты должны **уже существовать** на Hugging Face
- ✅ У тебя должен быть **доступ** к этим датасетам
- ✅ Токен должен иметь **write** права
- ✅ Пользователи **не увидят** эти имена - они скрыты в коде

## Что происходит

Когда пользователь нажимает "Publish":
1. Система берет имена датасетов из конфига (невидимо для пользователя)
2. Загружает оба датасета с HF
3. Обновляет их (перезаливает)
4. Показывает сообщение "Dataset published successfully!" (магия ✨)




