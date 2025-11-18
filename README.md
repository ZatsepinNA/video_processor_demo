# Video Processor Demo

Demo version of the Video Dataset Toolkit for Moscow City University.

## Features

- **6 JSON Uploads**: Each task requires 6 JSON annotation files (instead of 2)
- **Demo Processing**: Fake processing with progress bar (no actual processing)
- **Simplified Publish**: Upload existing datasets from Hugging Face
- **White-Red Design**: University branding with logo

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python run.py
```

3. Access at: http://localhost:5002

## Demo Mode

- JSON files are saved locally in `demo_uploads/<task_id>/`
- Processing is simulated (just shows progress bar)
- Publishing requires HF token and two dataset names (doesn't actually upload)

## Logo

SVG логотип уже создан в `app/static/logo.svg`. Если нужно заменить на PNG, поместите файл как `app/static/logo.png`.

## JSON файлы

Для демо-проекта подойдет **любой валидный JSON файл**. Система проверяет только корректность JSON формата.

- Минимальный пример: `{"test": "data"}`
- Можно использовать формат Label Studio для реалистичности
- См. `EXAMPLE_JSON_FORMAT.md` для примеров

Файлы сохраняются в `demo_uploads/<task_id>/annotation_1.json` ... `annotation_6.json`


