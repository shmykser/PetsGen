Минимальный набор для генерации изображений существ

Содержимое
- config/settings.py — глобальные настройки (модели, пресеты, API, файлы)
- promt_gen.py — логический генератор характеристик и промптов
- image_gen.py — генерация изображений через Hugging Face Inference API
- generated_creatures/ — результаты (png + json)
- requirements.txt — зависимости

Установка
1) Python 3.10+
2) pip install -r requirements.txt
3) создайте .env:

HF_API_TOKEN=your_hf_token_here

Использование
- CLI демо: python promt_gen.py
- Генерация изображения: python image_gen.py


