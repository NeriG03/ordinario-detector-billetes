# 🚀 Inicio Rápido - Detector de Billetes Mexicanos

## 📋 Resumen del Proyecto

Has completado la **FASE 1** - Estructura del proyecto ✅

**Estado actual:**
- ✅ 226 imágenes organizadas y listas para etiquetar
- ✅ Scripts de entrenamiento preparados
- ✅ Script de detección en tiempo real listo
- ⏳ Pendiente: Etiquetar las imágenes

---

## 🎯 Siguientes Pasos

### PASO 1: Instalar Dependencias (5 minutos)

```bash
# Crear entorno virtual (recomendado)
python -m venv venv
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

---

### PASO 2: Etiquetar Imágenes (1-3 horas)

Tienes **DOS OPCIONES**:

#### Opción A: Roboflow (Más Fácil) 🌟
```
1. Ir a: https://roboflow.com
2. Crear proyecto de Object Detection
3. Subir imágenes de: dataset/unlabeled_images/
4. Etiquetar con clases: billete-20, billete-50, billete-100, billete-200
5. Generate (70/20/10 split)
6. Export en formato YOLOv8
7. Copiar archivos a dataset/images/ y dataset/labels/
```

#### Opción B: LabelImg (Local) 💻
```bash
# Instalar
pip install labelImg

# Ejecutar
labelImg dataset/unlabeled_images/ dataset/classes.txt

# Etiquetar con: W (crear box), D (siguiente)

# Dividir dataset
python scripts/split_dataset.py
```

**Ver detalles en:** `GUIA_ETIQUETADO.md`

---

### PASO 3: Verificar Dataset

```bash
python scripts/check_dataset.py
```

---

### PASO 4: Entrenar Modelo (30-120 minutos)

```bash
python scripts/train.py
```

**Recursos necesarios:**
- GPU: ~15-30 minutos
- CPU: ~1-2 horas

**Resultado:** Modelo guardado en `models/billete_detector/weights/best.pt`

---

### PASO 5: Probar Detección en Tiempo Real

```bash
python scripts/detect_camera.py
```

**Controles:**
- `q` = Salir

---

## 📊 Información del Dataset

| Denominación | Imágenes |
|--------------|----------|
| $20 pesos    | 20       |
| $50 pesos    | 63       |
| $100 pesos   | 73       |
| $200 pesos   | 70       |
| **TOTAL**    | **226**  |

---

## 📁 Estructura del Proyecto

```
ordinario-detector-billetes/
│
├── 📂 dataset/
│   ├── unlabeled_images/      ← 226 imágenes listas para etiquetar
│   ├── images/                ← Aquí irán las imágenes divididas
│   │   ├── train/
│   │   ├── val/
│   │   └── test/
│   ├── labels/                ← Aquí irán las etiquetas
│   │   ├── train/
│   │   ├── val/
│   │   └── test/
│   └── classes.txt            ← Lista de clases
│
├── 📂 scripts/
│   ├── prepare_images.py      ✅ Ya ejecutado
│   ├── check_dataset.py       ← Verificar progreso
│   ├── split_dataset.py       ← Para LabelImg
│   ├── train.py               ← Entrenar modelo
│   └── detect_camera.py       ← Detección en tiempo real
│
├── 📂 models/                  ← Modelos entrenados (después)
│
├── dataset.yaml               ← Configuración YOLO
├── requirements.txt           ← Dependencias
├── README.md                  ← Documentación completa
├── GUIA_ETIQUETADO.md        ← Guía de etiquetado
└── INICIO_RAPIDO.md          ← Este archivo
```

---

## 🛠️ Scripts Útiles

```bash
# Verificar estado del dataset
python scripts/check_dataset.py

# Dividir dataset (después de LabelImg)
python scripts/split_dataset.py

# Entrenar modelo
python scripts/train.py

# Detección en tiempo real
python scripts/detect_camera.py

# Detección con umbral personalizado
python scripts/detect_camera.py --conf 0.7
```

---

## ⚡ Comandos Rápidos

```bash
# Setup completo
python -m venv venv && source venv/bin/activate && pip install -r requirements.txt

# Flujo completo (después de etiquetar)
python scripts/check_dataset.py && \
python scripts/train.py && \
python scripts/detect_camera.py
```

---

## 📚 Documentación

- **README.md** - Documentación completa y detallada
- **GUIA_ETIQUETADO.md** - Guía paso a paso de etiquetado
- **INICIO_RAPIDO.md** - Este archivo (referencia rápida)

---

## 💡 Tips Importantes

1. **Etiquetado:** Sé consistente con los bounding boxes
2. **Iluminación:** Etiqueta billetes en diferentes condiciones de luz
3. **Ángulos:** Incluye diferentes perspectivas
4. **Paciencia:** El etiquetado toma tiempo pero es crucial
5. **GPU:** Si tienes GPU disponible, el entrenamiento será mucho más rápido

---

## 🆘 Solución de Problemas

### No tengo GPU
```
✅ No hay problema, el entrenamiento tomará más tiempo pero funcionará
```

### Error al instalar torch
```bash
# Instalar versión CPU
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

### Cámara no funciona
```python
# En detect_camera.py, cambiar:
cap = cv2.VideoCapture(0)  # Probar con 1, 2, etc.
```

---

## 🎯 Estado Actual

```
✅ Estructura del proyecto
✅ Scripts preparados
✅ 226 imágenes organizadas
⏳ Etiquetar imágenes (siguiente paso)
⏳ Entrenar modelo
⏳ Probar detección
```

---

**¡Todo está listo para empezar a etiquetar! 🚀**

**Siguiente acción:** Elige una herramienta de etiquetado (Roboflow o LabelImg) y comienza.

Ver: `GUIA_ETIQUETADO.md` para instrucciones detalladas.

