# Формат JSON файлов для демо-проекта

## Минимальные требования

В демо-проекте JSON файлы **просто проверяются на валидность JSON**. Любой корректный JSON файл будет принят.

## Для реалистичности (опционально)

Если хотите, чтобы JSON выглядели как настоящие аннотации из Label Studio, используйте следующий формат:

### Формат Label Studio (базовый)

```json
{
  "annotations": [
    {
      "result": [
        {
          "from_name": "box",
          "to_name": "video",
          "type": "videorectangle",
          "value": {
            "sequence": [
              {
                "frame": 1,
                "enabled": true,
                "time": 10.5,
                "x": 25.0,
                "y": 30.0,
                "width": 15.0,
                "height": 35.0
              },
              {
                "frame": 2,
                "enabled": true,
                "time": 12.3,
                "x": 25.0,
                "y": 30.0,
                "width": 15.0,
                "height": 35.0
              }
            ]
          }
        },
        {
          "from_name": "subject",
          "to_name": "video",
          "type": "choices",
          "value": {
            "choices": ["Учитель"]
          }
        },
        {
          "from_name": "category",
          "to_name": "video",
          "type": "choices",
          "value": {
            "choices": ["Педагогические действия"]
          }
        }
      ]
    }
  ]
}
```

### Минимальный валидный JSON (для демо)

Для демо-проекта достаточно даже такого простого JSON:

```json
{
  "task_id": "task01",
  "json_number": 1,
  "segments": [
    {
      "start": 10.5,
      "end": 15.2,
      "label": "segment_1"
    }
  ]
}
```

Или даже просто:

```json
{
  "demo": true,
  "message": "This is a demo JSON file"
}
```

## Итого

**Для демо-проекта:**
- ✅ Любой валидный JSON файл подойдет
- ✅ Можно использовать простые JSON с любыми данными
- ✅ Можно использовать формат Label Studio для реалистичности

**Файлы сохраняются в:**
- `demo_uploads/<task_id>/annotation_1.json`
- `demo_uploads/<task_id>/annotation_2.json`
- ... и так далее до `annotation_6.json`

## Примеры для тестирования

### Пример 1: Простой JSON
```json
{"test": "data", "number": 1}
```

### Пример 2: JSON с массивом
```json
{"items": [1, 2, 3], "name": "test"}
```

### Пример 3: JSON с вложенными объектами
```json
{
  "task": "task01",
  "data": {
    "segments": 5,
    "status": "ready"
  }
}
```

Все эти примеры будут приняты демо-проектом! 🎉




