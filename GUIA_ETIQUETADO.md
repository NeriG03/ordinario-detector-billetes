# 🏷️ Guía Rápida de Etiquetado

## ✅ Estado Actual

Ya tienes **226 imágenes** preparadas en:
```
dataset/unlabeled_images/
```

## 🎯 Dos Opciones para Etiquetar

---

### 🌟 OPCIÓN 1: Roboflow (MÁS FÁCIL - Recomendada)

**Ventajas:**
- ✅ Interfaz web intuitiva
- ✅ Divide automáticamente train/val/test
- ✅ Exporta directamente en formato YOLO
- ✅ Gratis para proyectos pequeños

**Pasos rápidos:**

1. **Ir a:** https://roboflow.com/
2. **Crear cuenta** (gratis)
3. **Create New Project:**
   - Name: "Detector Billetes Mexicanos"
   - Type: "Object Detection"
4. **Upload** → Seleccionar todas las imágenes de `dataset/unlabeled_images/`
5. **Annotate** → Para cada imagen:
   - Dibujar rectángulo alrededor del billete
   - Asignar clase: `billete-20`, `billete-50`, `billete-100`, o `billete-200`
6. **Generate Dataset:**
   - Split: 70/20/10
   - Augmentation (opcional): Flip, Rotate ±10°, Brightness ±15%
7. **Export** → Formato: "YOLOv8" → Download
8. **Descomprimir y copiar:**
   ```bash
   # Copiar las carpetas descargadas
   cp -r <descarga>/train/images/* dataset/images/train/
   cp -r <descarga>/train/labels/* dataset/labels/train/
   cp -r <descarga>/valid/images/* dataset/images/val/
   cp -r <descarga>/valid/labels/* dataset/labels/val/
   cp -r <descarga>/test/images/* dataset/images/test/
   cp -r <descarga>/test/labels/* dataset/labels/test/
   ```

**⏱️ Tiempo estimado:** 1-2 horas

---

### 💻 OPCIÓN 2: LabelImg (Local)

**Ventajas:**
- ✅ Todo en tu computadora
- ✅ No requiere internet
- ✅ Control total

**Pasos rápidos:**

1. **Instalar:**
   ```bash
   pip install labelImg
   ```

2. **Ejecutar:**
   ```bash
   labelImg dataset/unlabeled_images/ dataset/classes.txt
   ```

3. **Configurar:**
   - Click en "View" → "Auto Save mode" (recomendado)
   - Verificar que dice "YOLO" (no PascalVOC)

4. **Etiquetar:**
   - `W` = Crear bounding box
   - Dibujar alrededor del billete
   - Seleccionar clase correcta
   - `Ctrl+S` = Guardar
   - `D` = Siguiente imagen

5. **Dividir dataset:**
   ```bash
   python scripts/split_dataset.py
   ```

**⏱️ Tiempo estimado:** 2-3 horas

---

## 📝 Tips de Etiquetado

### ✅ Hacer:
- **Incluir todo el billete** en el bounding box
- **Ser consistente** con el tamaño del box
- **Etiquetar billetes parciales** si son reconocibles
- **Revisar la clase** antes de guardar

### ❌ Evitar:
- Box muy ajustado (dejar un poco de margen)
- Box muy grande (incluir mucho fondo)
- Saltar imágenes difíciles
- Mezclar clases

### 💡 Ejemplos:

**Bounding Box Correcto:**
```
┌─────────────────────────┐
│  [_______________]      │  ← Incluye todo el billete
│  │   BILLETE $50  │     │     con pequeño margen
│  [───────────────]      │
└─────────────────────────┘
```

**Bounding Box Incorrecto:**
```
┌─────────────────────────┐
│  _______________        │  ← Muy ajustado o
│ [  BILLETE $50  ]       │     demasiado grande
│  ───────────────        │
└─────────────────────────┘
```

---

## 📊 Clases a Etiquetar

| Clase | Nombre | Cantidad |
|-------|--------|----------|
| 0 | `billete-20` | 20 imágenes |
| 1 | `billete-50` | 63 imágenes |
| 2 | `billete-100` | 73 imágenes |
| 3 | `billete-200` | 70 imágenes |

**Total: 226 imágenes**

---

## ✅ Siguiente Paso

Una vez que termines de etiquetar y tengas las imágenes organizadas en:
```
dataset/
├── images/
│   ├── train/
│   ├── val/
│   └── test/
└── labels/
    ├── train/
    ├── val/
    └── test/
```

**Entrena el modelo:**
```bash
python scripts/train.py
```

---

## 🆘 ¿Necesitas Ayuda?

- Ver README.md para instrucciones completas
- Consultar la documentación de Roboflow o LabelImg
- Revisar ejemplos de etiquetado en línea

---

**¡Éxito con el etiquetado! 🚀**

