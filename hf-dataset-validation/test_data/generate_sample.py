#!/usr/bin/env python3
"""Genera un dataset de prueba con 20 filas (16 train, 4 test)."""
import pandas as pd
import os

# Datos de ejemplo: reseñas de películas (texto) y sentimiento (label)
data = [
    # Train (16)
    {"text": "Excellent movie, loved it!", "label": 1, "split": "train"},
    {"text": "Terrible acting, waste of time.", "label": 0, "split": "train"},
    {"text": "Great story and amazing visuals.", "label": 1, "split": "train"},
    {"text": "Boring and too long.", "label": 0, "split": "train"},
    {"text": "A masterpiece of cinema.", "label": 1, "split": "train"},
    {"text": "Could have been better.", "label": 0, "split": "train"},
    {"text": "Loved the characters and plot.", "label": 1, "split": "train"},
    {"text": "Worst movie I've seen this year.", "label": 0, "split": "train"},
    {"text": "Highly recommended for families.", "label": 1, "split": "train"},
    {"text": "Disappointing ending.", "label": 0, "split": "train"},
    {"text": "Fantastic performances by the cast.", "label": 1, "split": "train"},
    {"text": "Not worth the ticket price.", "label": 0, "split": "train"},
    {"text": "A true classic in the making.", "label": 1, "split": "train"},
    {"text": "Poor script and direction.", "label": 0, "split": "train"},
    {"text": "Laughed and cried, perfect balance.", "label": 1, "split": "train"},
    {"text": "Too many plot holes.", "label": 0, "split": "train"},
    # Test (4)
    {"text": "Absolutely brilliant experience.", "label": 1, "split": "test"},
    {"text": "Complete disaster from start to finish.", "label": 0, "split": "test"},
    {"text": "Surprisingly good, exceeded expectations.", "label": 1, "split": "test"},
    {"text": "Mediocre at best.", "label": 0, "split": "test"},
]

df = pd.DataFrame(data)

# Guardar como CSV
output_path = os.path.join(os.path.dirname(__file__), "sample_reviews.csv")
df.to_csv(output_path, index=False)

print(f"Dataset generado con {len(df)} filas:")
print(df["split"].value_counts().to_string())
print(f"\nGuardado en: {output_path}")
