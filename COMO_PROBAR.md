# 🧪 Cómo Probar el Modelo Entrenado

Tu modelo YOLOv8 se entrenó exitosamente y está listo para usar.

**Ubicación del modelo:** `models/billete_detector/weights/best.pt`

---

## 🎥 1. Detección en Tiempo Real con Cámara (RECOMENDADO)

La forma más impresionante de probar tu detector:

```bash
# Activar entorno virtual
source venv/bin/activate

# Ejecutar detector
python scripts/detect_camera.py
```

**Controles:**
- `q` = Salir de la detección

**Ajustar umbral de confianza:**
```bash
# Más estricto (solo detecciones muy seguras)
python scripts/detect_camera.py --conf 0.7

# Menos estricto (detecta más pero con menor certeza)
python scripts/detect_camera.py --conf 0.3

# Por defecto
python scripts/detect_camera.py --conf 0.5
```

**Colores en pantalla:**
- 🟢 Verde = Billete de $20
- 🔵 Azul = Billete de $50
- 🟠 Naranja = Billete de $100
- 🔴 Rojo = Billete de $200

---

## 📸 2. Probar con Imágenes de Test

Prueba el modelo con las 20 imágenes del conjunto de test:

```bash
source venv/bin/activate
python scripts/test_images.py
```

Esto mostrará cada imagen con las detecciones. Presiona cualquier tecla para avanzar.

**Con umbral personalizado:**
```bash
python scripts/test_images.py --conf 0.6
```

---

## 📊 3. Ver Métricas del Entrenamiento

### Abrir las gráficas generadas:

```bash
# Ver todas las gráficas
xdg-open models/billete_detector/results.png
xdg-open models/billete_detector/confusion_matrix.png
xdg-open models/billete_detector/BoxPR_curve.png
```

### Archivos de métricas disponibles:

| Archivo | Descripción |
|---------|-------------|
| `results.png` | Gráfica completa con todas las métricas |
| `confusion_matrix.png` | Matriz de confusión (errores de clasificación) |
| `confusion_matrix_normalized.png` | Matriz normalizada |
| `BoxPR_curve.png` | Curva Precisión-Recall |
| `BoxF1_curve.png` | Curva F1-Score |
| `val_batch0_pred.jpg` | Ejemplos de predicciones en validación |
| `results.csv` | Métricas por época (para análisis) |

### Ver métricas finales en terminal:

```bash
# Ver últimas líneas del CSV con las métricas finales
tail -5 models/billete_detector/results.csv
```

---

## 🔍 4. Hacer Predicciones en una Imagen Específica

Si quieres probar con una imagen específica, puedes usar Python directamente:

```python
from ultralytics import YOLO
import cv2

# Cargar modelo
model = YOLO('models/billete_detector/weights/best.pt')

# Hacer predicción
results = model('ruta/a/tu/imagen.jpg', conf=0.5)

# Mostrar resultado
results[0].show()

# Guardar resultado
results[0].save('resultado.jpg')
```

O desde terminal:

```bash
source venv/bin/activate
python -c "from ultralytics import YOLO; YOLO('models/billete_detector/weights/best.pt')('tu_imagen.jpg', conf=0.5, save=True)"
```

---

## 📈 5. Evaluar en el Conjunto de Test

Para obtener métricas cuantitativas en el conjunto de test:

```python
from ultralytics import YOLO

model = YOLO('models/billete_detector/weights/best.pt')
metrics = model.val(data='dataset.yaml', split='test')

print(f"mAP50: {metrics.box.map50:.4f}")
print(f"mAP50-95: {metrics.box.map:.4f}")
print(f"Precisión: {metrics.box.mp:.4f}")
print(f"Recall: {metrics.box.mr:.4f}")
```

O desde terminal:

```bash
source venv/bin/activate
yolo val model=models/billete_detector/weights/best.pt data=dataset.yaml split=test
```

---

## 🎯 6. Probar con Nuevas Imágenes

Si tienes nuevas fotos de billetes:

```bash
# Crear carpeta para nuevas imágenes
mkdir test_nuevas

# Copiar tus imágenes ahí
# cp tus_fotos/* test_nuevas/

# Hacer predicciones
source venv/bin/activate
yolo predict model=models/billete_detector/weights/best.pt source=test_nuevas/ conf=0.5 save=True
```

Los resultados se guardarán en `runs/detect/predict/`

---

## 🚀 Resumen de Comandos Rápidos

```bash
# Activar entorno (siempre primero)
source venv/bin/activate

# Detección con cámara (tiempo real)
python scripts/detect_camera.py

# Probar con imágenes de test
python scripts/test_images.py

# Ver métricas del modelo
yolo val model=models/billete_detector/weights/best.pt data=dataset.yaml

# Predicción en una carpeta
yolo predict model=models/billete_detector/weights/best.pt source=carpeta/ save=True
```

---

## 💡 Tips para Mejores Resultados

### Durante la detección en vivo:

1. **Iluminación:** Usa buena luz, evita sombras fuertes
2. **Distancia:** Mantén el billete a 20-40 cm de la cámara
3. **Fondo:** Preferiblemente fondo claro y uniforme
4. **Movimiento:** Mantén el billete estable por 1-2 segundos
5. **Ángulo:** Muestra el billete de frente, no muy inclinado

### Si las detecciones no son buenas:

1. **Bajar el umbral:** `--conf 0.3` (detecta más)
2. **Subir el umbral:** `--conf 0.7` (solo detecciones seguras)
3. **Mejorar condiciones:** Mejor luz, menos movimiento
4. **Re-entrenar:** Con más imágenes o más épocas

---

## 📊 Interpretar las Métricas

### En el archivo `results.png`:

- **mAP50:** Precisión media a 50% IoU (debe ser > 0.8)
- **mAP50-95:** Precisión media en varios IoU (debe ser > 0.5)
- **Precision:** Qué tan seguro es cuando detecta (debe ser > 0.8)
- **Recall:** Qué tan bien encuentra todos los billetes (debe ser > 0.7)
- **Loss:** Debe bajar consistentemente

### En la matriz de confusión:

- Diagonal principal = Predicciones correctas ✅
- Fuera de diagonal = Confusiones ❌
- Background = Falsos positivos/negativos

---

## 🎉 ¡Listo para Probar!

**Comando más rápido para empezar:**
```bash
source venv/bin/activate && python scripts/detect_camera.py
```

**¿Problemas?** Revisa el README.md o INICIO_RAPIDO.md

---

¡Disfruta tu detector de billetes! 💵🚀

