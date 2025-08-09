#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Минимальные настройки для генерации изображений (ядро проекта)
Содержит только то, что требуется для promt_gen.py и image_gen.py
"""

from typing import Dict, Any

# ============================================================================
# МОДЕЛИ ДЛЯ ГЕНЕРАЦИИ ИЗОБРАЖЕНИЙ
# ============================================================================

# Современные модели для генерации изображений на Hugging Face
MODELS = {
    "stable-diffusion-xl": {
        "model_id": "stabilityai/stable-diffusion-xl-base-1.0",
        "description": "Stable Diffusion XL - лучшее качество"
    },
    "flux1-dev": {
        "model_id": "black-forest-labs/FLUX.1-dev",
        "description": "FLUX.1-dev - быстрая генерация с хорошим качеством"
    },
    "flux1-schnell": {
        "model_id": "black-forest-labs/FLUX.1-schnell",
        "description": "FLUX.1-schnell - сверхбыстрая генерация"
    }
}

# ============================================================================
# НАСТРОЙКИ ПО УМОЛЧАНИЮ
# ============================================================================

# Базовые настройки для генерации изображений
DEFAULT_SETTINGS = {
    "steps": 30,  # Количество шагов генерации (больше = лучше качество, но медленнее)
    "guidance_scale": 8.5,  # Степень следования промпту (больше = точнее, но менее креативно)
    "width": 1024,  # Ширина изображения в пикселях
    "height": 1024,  # Высота изображения в пикселях
    "negative_prompt": "blurry, low quality, watermark, text, logo, extra limbs, cropped, cut off, deformed, ugly, bad anatomy, disfigured, poorly drawn face, mutated, extra limb, poorly drawn hands, missing limb, floating limbs, disconnected limbs, malformed hands, blur, out of focus, long neck, long body, mutated hands and fingers, out of frame, double, two heads, blurred, ugly, disfigured, too many limbs, deformed, repetitive, black and white, grainy, extra limbs, bad anatomy, high contrast, overexposed, underexposed, over-saturated, under-saturated, low quality, low quality multiple views, worst quality, low quality, normal quality, jpeg artifacts, signature, watermark, username, blurry, cartoon, anime, illustration, drawing, painting, sketch, 2d, flat, stylized, unrealistic, fantasy art style, digital art style"
}

# ============================================================================
# ПРЕСЕТЫ КАЧЕСТВА
# ============================================================================

# Предустановленные настройки качества для разных сценариев
QUALITY_PRESETS = {
    "fast": {
        "steps": 20,
        "guidance_scale": 7.0,
        "width": 512,
        "height": 512,
        "description": "Быстрая генерация для тестирования"
    },
    "balanced": {
        "steps": 25,
        "guidance_scale": 8.0,
        "width": 768,
        "height": 768,
        "description": "Баланс между скоростью и качеством"
    },
    "high": {
        "steps": 30,
        "guidance_scale": 8.5,
        "width": 1024,
        "height": 1024,
        "description": "Высокое качество для финальных изображений"
    },
    "ultra": {
        "steps": 40,
        "guidance_scale": 9.0,
        "width": 1024,
        "height": 1024,
        "description": "Максимальное качество (медленно)"
    }
}


# ============================================================================
# НАСТРОЙКИ ФАЙЛОВ
# ============================================================================

# Настройки для работы с файлами
FILE_SETTINGS = {
    "output_dir": "generated_creatures",  # Директория для сохранения результатов
    "max_filename_length": 50,  # Максимальная длина имени файла
    "safe_filename_chars": r'[<>:"/\\|?*]',  # Символы для замены в именах файлов
    "replacement_char": "_"  # Символ для замены недопустимых символов
}

# ============================================================================
# ПРОМПТЫ ДЛЯ РЕАЛИЗМА
# ============================================================================

# Промпты для более реалистичных изображений
REALISM_PROMPTS = {
    "photorealistic": "photorealistic, hyperrealistic, ultra realistic, detailed skin texture, natural lighting, professional photography, wildlife photography, nature documentary, National Geographic style, detailed fur, detailed scales, detailed feathers, natural environment, realistic anatomy, detailed eyes, detailed features, high resolution, 8k, professional camera, natural colors, realistic shadows, depth of field, bokeh, natural pose, realistic proportions",
    "scientific": "scientific illustration, biological accuracy, anatomical correctness, detailed study, specimen photography, museum quality, scientific documentation, precise details, accurate proportions, realistic textures, natural behavior, environmental context, detailed observation, scientific accuracy, research quality, specimen detail, natural habitat, ecological accuracy",
    "wildlife": "wildlife photography, natural behavior, wild animal, natural habitat, environmental photography, nature documentary, realistic animal behavior, natural lighting, outdoor photography, natural environment, realistic fur texture, realistic scale texture, realistic feather texture, natural pose, realistic proportions, natural colors, realistic shadows, depth of field, natural background, ecological accuracy",
    "portrait": "professional portrait photography, studio lighting, natural skin texture, detailed features, realistic eyes, natural expression, professional camera, high resolution, detailed hair, natural lighting, realistic shadows, depth of field, professional photography, natural colors, realistic proportions, detailed anatomy, natural pose, realistic details"
}

# ============================================================================
# СТАДИИ РАЗВИТИЯ СУЩЕСТВА И МОДИФИКАТОРЫ ПРОМПТОВ
# ============================================================================

# Локализованные названия стадий
CREATURE_LIFE_STAGES = {
    "egg": {"ru": "яйцо", "en": "egg"},
    "baby": {"ru": "детёныш", "en": "hatchling"},
    "adult": {"ru": "взрослая особь", "en": "adult"}
}

# Текстовые модификаторы для стилистики каждой стадии
STAGE_PROMPT_MODIFIERS = {
    "egg": {
        "ru": "одиночное яйцо, узнаваемые узоры на скорлупе, отсылки к покровам и окраске вида, гладкая/текстурная скорлупа, лёгкие намёки на форму будущих придатков",
        "en": "single egg, recognizable shell patterns, hints of the species' surface and palette, textured shell, subtle motifs of future appendages"
    },
    "baby": {
        "ru": "умилительные пропорции, крупные глаза, большая голова, мягкие черты, короткие конечности, нежные покровы",
        "en": "cute proportions, large eyes, bigger head, soft features, short limbs, tender coverings"
    },
    "adult": {
        "ru": "полностью сформировавшиеся признаки вида, выразительная анатомия, зрелые способности",
        "en": "fully developed species traits, expressive anatomy, mature abilities"
    }
}

# ============================================================================
# НЕГАТИВНЫЕ ПРОМПТЫ ПО СТАДИЯМ
# ============================================================================

# Дополнительные (узкоспециализированные) негативные промпты для каждой стадии развития
# ВАЖНО: Эти строки на английском, т.к. модели лучше понимают негативные запросы на EN
STAGE_NEGATIVE_PROMPTS = {
    "egg": "eyes, pupils, eyelids, face, mouth, beak, teeth, lips, limbs, legs, arms, hands, feet, claws, wings, tail, open egg, cracked shell, broken shell, embryo, fetus, creature visible, animal inside, multiple eggs, nest, characters, text, logo",
    "baby": "adult proportions, muscular, overly defined muscles, scars, battle damage, aggressive posture, fully developed horns, heavy armor, weapons, complex accessories, elderly features, deep wrinkles",
    "adult": "baby-like proportions, chibi, oversized eyes, pacifier, toys, diaper, cute cartoon style, egg shell, nest"
}

def get_stage_negative_prompt(stage_key: str, include_global: bool = True) -> str:
    """
    Возвращает негативный промпт для указанной стадии. Можно объединить с глобальным.
    
    Args:
        stage_key: "egg" | "baby" | "juvenile" | "adult"
        include_global: объединить с DEFAULT_SETTINGS["negative_prompt"]
    """
    base = DEFAULT_SETTINGS.get("negative_prompt", "") if include_global else ""
    stage_np = STAGE_NEGATIVE_PROMPTS.get(stage_key, "")
    if base and stage_np:
        return f"{base}, {stage_np}"
    return stage_np or base

# ============================================================================
# ДОП. ВЫБОР СРЕД: ПОДТИПЫ НАЗЕМНОЙ СРЕДЫ И ПУЛ ДЛЯ РАНДОМА
# ============================================================================

# Подтипы наземной среды: разные варианты одной и той же среды для повышения вероятности и разнообразия
TERRESTRIAL_SUBHABITATS = {
    "forest": {
        "ru_name": "лесная",
        "en_name": "forest",
        "bg_ru": "лесная наземная среда обитания",
        "bg_en": "terrestrial forest environment"
    },
    "grassland": {
        "ru_name": "полево-луговая",
        "en_name": "grassland",
        "bg_ru": "полево-луговая наземная среда обитания",
        "bg_en": "terrestrial grassland environment"
    },
    "mountain": {
        "ru_name": "горная",
        "en_name": "mountain",
        "bg_ru": "горная наземная среда обитания",
        "bg_en": "terrestrial mountain environment"
    }
}

# Пул для выбора среды: повторное включение наземных подтипов увеличивает шанс наземной среды без изменения Enum
HABITAT_SELECTION_POOL = [
    "TERRESTRIAL:forest",
    "TERRESTRIAL:grassland",
    "TERRESTRIAL:mountain",
    "AQUATIC",
    "AERIAL",
    "UNDERGROUND",
    "AMPHIBIOUS",
    "COSMIC",
    "VOLCANIC",
    "ARCTIC",
    "DESERT",
    "SWAMP",
]

def get_habitat_selection_pool():
    return HABITAT_SELECTION_POOL[:]

def get_terrestrial_subhabitats():
    return TERRESTRIAL_SUBHABITATS.copy()

# ============================================================================
# НАСТРОЙКИ ПО УМОЛЧАНИЮ ДЛЯ ГЕНЕРАЦИИ
# ============================================================================

# Настройки по умолчанию для генерации существ
GENERATION_DEFAULTS = {
    "preferred_model": "flux1-dev",  # Модель по умолчанию
    "realism_style": "photorealistic",  # Стиль реализма по умолчанию
    "quality_preset": "high"  # Пресет качества по умолчанию
}

# ============================================================================
# НАСТРОЙКИ API
# ============================================================================

# Настройки для работы с Hugging Face API
API_SETTINGS = {
    "base_url": "https://api-inference.huggingface.co",
    "timeout": 120,  # Таймаут запроса в секундах
    "default_model": "black-forest-labs/FLUX.1-dev"  # Модель по умолчанию для huggingface_hub
}

# ============================================================================
# ФУНКЦИИ ДЛЯ РАБОТЫ С НАСТРОЙКАМИ
# ============================================================================

def get_quality_settings(preset: str = "high") -> Dict[str, Any]:
    """
    Возвращает настройки качества для генерации
    
    Args:
        preset (str): Название пресета ("fast", "balanced", "high", "ultra")
    
    Returns:
        Dict[str, Any]: Словарь с настройками качества
    """
    return QUALITY_PRESETS.get(preset, QUALITY_PRESETS["high"])

def get_model_info(model_name: str) -> Dict[str, str]:
    """
    Возвращает информацию о модели
    
    Args:
        model_name (str): Название модели
    
    Returns:
        Dict[str, str]: Информация о модели
    """
    return MODELS.get(model_name, {})

def get_all_models() -> Dict[str, Dict[str, str]]:
    """
    Возвращает все доступные модели
    
    Returns:
        Dict[str, Dict[str, str]]: Словарь всех моделей
    """
    return MODELS.copy()

def get_default_settings() -> Dict[str, Any]:
    """
    Возвращает настройки по умолчанию
    
    Returns:
        Dict[str, Any]: Настройки по умолчанию
    """
    return DEFAULT_SETTINGS.copy()

def get_animation_settings() -> Dict[str, Any]:  # legacy stub (удалено)
    raise NotImplementedError("Animation settings are not part of minimal core")

def get_volumetric_settings() -> Dict[str, Any]:  # legacy stub (удалено)
    raise NotImplementedError("Volumetric settings are not part of minimal core")

def get_file_settings() -> Dict[str, Any]:
    """
    Возвращает настройки файлов
    
    Returns:
        Dict[str, Any]: Настройки файлов
    """
    return FILE_SETTINGS.copy()

def get_api_settings() -> Dict[str, Any]:
    """
    Возвращает настройки API
    
    Returns:
        Dict[str, Any]: Настройки API
    """
    return API_SETTINGS.copy()

def get_realism_prompt(style: str = "photorealistic") -> str:
    """
    Возвращает промпт для реалистичного стиля
    
    Args:
        style (str): Стиль реализма ("photorealistic", "scientific", "wildlife", "portrait")
    
    Returns:
        str: Промпт для реалистичного стиля
    """
    return REALISM_PROMPTS.get(style, REALISM_PROMPTS["photorealistic"])

def get_all_realism_styles() -> Dict[str, str]:
    """
    Возвращает все доступные стили реализма
    
    Returns:
        Dict[str, str]: Словарь всех стилей реализма
    """
    return REALISM_PROMPTS.copy()

def get_generation_defaults() -> Dict[str, str]:
    """
    Возвращает настройки по умолчанию для генерации
    
    Returns:
        Dict[str, str]: Настройки по умолчанию
    """
    return GENERATION_DEFAULTS.copy()
