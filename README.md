# 💵 Detector de Billetes Mexicanos con YOLOv8

Sistema de detección de denominaciones de billetes mexicanos en tiempo real usando YOLO v8.

## 📊 Dataset

**Denominaciones detectadas:**
- Billete de $20 pesos
- Billete de $50 pesos
- Billete de $100 pesos
- Billete de $200 pesos

**Total de imágenes:** ~216 imágenes

## 🛠️ Instalación

### 1. Crear entorno virtual (recomendado)

```bash
python -m venv venv
source venv/bin/activate  # En Linux/Mac
# venv\Scripts\activate   # En Windows
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

## 📝 Proceso de Etiquetado de Imágenes

### Paso 1: Preparar las imágenes

Ejecuta el script para organizar todas las imágenes en una sola carpeta:

```bash
python scripts/prepare_images.py
```

Esto creará la carpeta `dataset/unlabeled_images/` con todas tus imágenes organizadas.

### Paso 2: Etiquetar las imágenes

Tienes **dos opciones** para etiquetar:

---

#### **OPCIÓN A: Roboflow (Recomendado - Más fácil)** 🌟

Roboflow es una plataforma online que facilita el etiquetado y genera automáticamente el dataset en formato YOLO.

**Pasos:**

1. **Crear cuenta gratuita:**
   - Ve a: https://roboflow.com/
   - Crea una cuenta gratuita

2. **Crear nuevo proyecto:**
   - Click en "Create New Project"
   - Nombre: "Detector Billetes Mexicanos"
   - Tipo: "Object Detection"
   - Annotation Group: "Billete"

3. **Subir imágenes:**
   - Click en "Upload"
   - Selecciona todas las imágenes de `dataset/unlabeled_images/`
   - Espera a que se carguen

4. **Etiquetar imágenes:**
   - Click en "Annotate"
   - Para cada imagen:
     - Dibuja un rectángulo (bounding box) alrededor del billete
     - Asigna la clase correcta: `billete-20`, `billete-50`, `billete-100`, o `billete-200`
     - Click en "Save"
   
   **Tips de etiquetado:**
   - El bounding box debe incluir todo el billete
   - Asegúrate de seleccionar la denominación correcta
   - Si hay múltiples billetes, etiqueta cada uno

5. **Generar dataset:**
   - Click en "Generate"
   - Train/Val/Test split: 70/20/10
   - Preprocessing: (dejar por defecto)
   - Augmentation: (opcional, pero recomendado)
     - Flip: Horizontal y Vertical
     - Rotation: ±10°
     - Brightness: ±15%
   - Click en "Generate"

6. **Exportar en formato YOLO:**
   - Click en "Export"
   - Formato: "YOLOv8"
   - Show download code: ✓
   - Click en "Download"

7. **Integrar con el proyecto:**
   - Descomprime el archivo descargado
   - Copia las carpetas `train`, `val`, `test` a:
     - `train/images/` → `dataset/images/train/`
     - `train/labels/` → `dataset/labels/train/`
     - `val/images/` → `dataset/images/val/`
     - `val/labels/` → `dataset/labels/val/`
     - `test/images/` → `dataset/images/test/`
     - `test/labels/` → `dataset/labels/test/`

---

#### **OPCIÓN B: LabelImg (Local - Manual)** 💻

LabelImg es una herramienta de escritorio para etiquetar imágenes localmente.

**Pasos:**

1. **Instalar LabelImg:**
   ```bash
   pip install labelImg
   ```

2. **Configurar para formato YOLO:**
   - Crea el archivo `dataset/classes.txt`:
   ```
   billete-20
   billete-50
   billete-100
   billete-200
   ```

3. **Ejecutar LabelImg:**
   ```bash
   labelImg dataset/unlabeled_images/ dataset/classes.txt
   ```

4. **Etiquetar imágenes:**
   - Click en "Change Save Dir" → selecciona `dataset/unlabeled_images/`
   - Asegúrate que dice "YOLO" (no "PascalVOC") en la parte inferior
   - Para cada imagen:
     - Presiona `W` para crear un bounding box
     - Dibuja el rectángulo alrededor del billete
     - Selecciona la clase correcta
     - Presiona `Ctrl+S` para guardar
     - Presiona `D` para siguiente imagen

5. **Dividir dataset manualmente:**
   
   Después de etiquetar, ejecuta este script para dividir train/val/test:
   
   ```python
   # Crear archivo: scripts/split_dataset.py
   # Ejecutar: python scripts/split_dataset.py
   ```

   (Si necesitas este script, pídemelo y lo creo)

---

## 🚀 Entrenamiento

Una vez que tengas el dataset etiquetado y organizado en las carpetas correctas:

```bash
python scripts/train.py
```

**Parámetros del entrenamiento:**
- Modelo base: YOLOv8n (nano - ligero y rápido)
- Épocas: 100
- Batch size: 16
- Imagen: 640x640
- Early stopping: 20 épocas sin mejora

**Tiempo estimado:** 
- Con GPU: 15-30 minutos
- Con CPU: 1-2 horas

## 🎥 Detección en Tiempo Real

Una vez entrenado el modelo, ejecuta:

```bash
python scripts/detect_camera.py
```

**Opciones:**
```bash
# Usar modelo específico
python scripts/detect_camera.py --model models/billete_detector/weights/best.pt

# Cambiar umbral de confianza
python scripts/detect_camera.py --conf 0.7
```

**Controles:**
- `q`: Salir

## 📁 Estructura del Proyecto

```
ordinario-detector-billetes/
├── billetes-20/              # Imágenes originales $20
├── billetes-50/              # Imágenes originales $50
├── billetes-100/             # Imágenes originales $100
├── billetes-200/             # Imágenes originales $200
├── dataset/
│   ├── images/
│   │   ├── train/           # Imágenes de entrenamiento
│   │   ├── val/             # Imágenes de validación
│   │   └── test/            # Imágenes de prueba
│   ├── labels/
│   │   ├── train/           # Etiquetas de entrenamiento (YOLO format)
│   │   ├── val/             # Etiquetas de validación
│   │   └── test/            # Etiquetas de prueba
│   └── unlabeled_images/    # Imágenes preparadas para etiquetar
├── models/
│   └── billete_detector/    # Modelo entrenado
│       └── weights/
│           ├── best.pt      # Mejor modelo
│           └── last.pt      # Último checkpoint
├── scripts/
│   ├── prepare_images.py    # Preparar imágenes para etiquetado
│   ├── train.py             # Script de entrenamiento
│   └── detect_camera.py     # Detección en tiempo real
├── dataset.yaml              # Configuración del dataset
├── requirements.txt          # Dependencias
└── README.md                # Este archivo
```

## 📝 Formato de Etiquetas YOLO

Cada imagen tiene un archivo `.txt` correspondiente con el mismo nombre en la carpeta `labels/`.

**Formato por línea:**
```
<class_id> <x_center> <y_center> <width> <height>
```

Donde:
- `class_id`: 0 (billete-20), 1 (billete-50), 2 (billete-100), 3 (billete-200)
- Todas las coordenadas están normalizadas (0-1)

**Ejemplo:**
```
2 0.5 0.5 0.8 0.6
```
→ Billete de $100 en el centro de la imagen

## 🎯 Tips para Mejor Rendimiento

1. **Etiquetado:**
   - Sé consistente con los bounding boxes
   - Incluye todo el billete, incluso si está parcialmente visible
   - Etiqueta billetes en diferentes ángulos y condiciones de luz

2. **Data Augmentation:**
   - Ya está configurado en el script de entrenamiento
   - Incluye rotaciones, flips, cambios de brillo

3. **Entrenamiento:**
   - Si el dataset es pequeño, considera usar más augmentation
   - Monitorea las gráficas de pérdida para evitar overfitting
   - Si tienes GPU, puedes aumentar el batch_size

4. **Detección:**
   - Ajusta el umbral de confianza según necesites
   - Buena iluminación mejora la detección
   - Mantén distancia moderada de la cámara

## 🐛 Solución de Problemas

### Error: "No module named 'ultralytics'"
```bash
pip install ultralytics
```

### Error: "No se pudo abrir la cámara"
- Verifica que tu cámara funcione
- Prueba cambiar el índice: `cv2.VideoCapture(1)` en `detect_camera.py`

### El modelo no detecta bien
- Verifica que las etiquetas estén correctas
- Aumenta el número de épocas
- Agrega más imágenes al dataset
- Revisa el umbral de confianza

## 📚 Recursos Adicionales

- [Documentación YOLOv8](https://docs.ultralytics.com/)
- [Roboflow Docs](https://docs.roboflow.com/)
- [Tutorial LabelImg](https://github.com/heartexlabs/labelImg)

## 👨‍💻 Autor

Proyecto de Minería de Datos - Detector de Billetes Mexicanos

---

**¿Necesitas ayuda?** Consulta la documentación o abre un issue.

