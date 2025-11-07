"""
Script para probar el modelo con imágenes de test
"""

from ultralytics import YOLO
from pathlib import Path
import cv2

def test_on_images(model_path=None, conf=0.5):
    """
    Prueba el modelo con imágenes del conjunto de test
    """
    
    project_root = Path(__file__).parent.parent
    
    # Cargar modelo
    if model_path is None:
        model_path = project_root / 'models' / 'billete_detector' / 'weights' / 'best.pt'
    
    print(f"📦 Cargando modelo: {model_path}")
    model = YOLO(str(model_path))
    
    # Directorio de imágenes de test
    test_dir = project_root / 'dataset' / 'images' / 'test'
    
    if not test_dir.exists():
        print("❌ No se encontró la carpeta de test")
        return
    
    # Obtener imágenes
    image_extensions = ['*.jpg', '*.jpeg', '*.png', '*.JPG', '*.JPEG', '*.PNG']
    images = []
    for ext in image_extensions:
        images.extend(test_dir.glob(ext))
    
    if len(images) == 0:
        print("❌ No se encontraron imágenes en el conjunto de test")
        return
    
    print(f"🖼️  Encontradas {len(images)} imágenes de test")
    print(f"🎯 Umbral de confianza: {conf}")
    print("\n" + "="*60)
    print("Presiona cualquier tecla para siguiente imagen, 'q' para salir")
    print("="*60 + "\n")
    
    # WORKAROUND: El modelo viejo tiene el mapeo incorrecto
    # Este diccionario corrige las predicciones del modelo antiguo
    class_correction = {
        'billetes-20': 'billetes-100',   # Modelo dice 20 → Es realmente 100
        'billetes-50': 'billetes-20',    # Modelo dice 50 → Es realmente 20
        'billetes-100': 'billetes-200',  # Modelo dice 100 → Es realmente 200
        'billetes-200': 'billetes-50'    # Modelo dice 200 → Es realmente 50
    }
    
    # Colores para cada denominación (BGR)
    colors = {
        'billetes-20': (0, 255, 0),      # Verde
        'billetes-50': (255, 0, 0),      # Azul
        'billetes-100': (0, 165, 255),   # Naranja
        'billetes-200': (0, 0, 255)      # Rojo
    }
    
    correct_predictions = 0
    total_predictions = 0
    
    for idx, img_path in enumerate(images, 1):
        print(f"[{idx}/{len(images)}] Procesando: {img_path.name}")
        
        # Leer imagen
        img = cv2.imread(str(img_path))
        
        if img is None:
            print(f"   ⚠️  No se pudo leer la imagen")
            continue
        
        # Hacer predicción
        results = model(img, conf=conf, verbose=False)
        
        # Procesar resultados
        detections = 0
        for result in results:
            boxes = result.boxes
            
            for box in boxes:
                detections += 1
                
                # Obtener coordenadas
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
                
                # Obtener confianza y clase
                confidence = float(box.conf[0])
                cls = int(box.cls[0])
                class_name_raw = model.names[cls]
                
                # WORKAROUND: Corregir la clase usando el diccionario
                class_name = class_correction.get(class_name_raw, class_name_raw)
                
                # Color según denominación
                color = colors.get(class_name, (255, 255, 255))
                
                # Dibujar bounding box
                cv2.rectangle(img, (x1, y1), (x2, y2), color, 3)
                
                # Preparar etiqueta
                denomination = class_name.replace('billetes-', '$')
                label = f"{denomination} ({confidence:.2f})"
                
                # Dibujar fondo para el texto
                (text_width, text_height), _ = cv2.getTextSize(
                    label, cv2.FONT_HERSHEY_SIMPLEX, 0.8, 2
                )
                cv2.rectangle(
                    img,
                    (x1, y1 - text_height - 10),
                    (x1 + text_width, y1),
                    color,
                    -1
                )
                
                # Dibujar texto
                cv2.putText(
                    img,
                    label,
                    (x1, y1 - 5),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (255, 255, 255),
                    2
                )
                
                print(f"   ✅ Detectado: {class_name} (confianza: {confidence:.2f})")
        
        if detections == 0:
            print(f"   ⚠️  No se detectó ningún billete")
        
        total_predictions += 1
        if detections > 0:
            correct_predictions += 1
        
        # Mostrar imagen
        cv2.imshow('Test - Detector de Billetes', img)
        
        # Esperar tecla
        key = cv2.waitKey(0) & 0xFF
        if key == ord('q'):
            print("\n👋 Prueba finalizada por el usuario")
            break
    
    cv2.destroyAllWindows()
    
    # Estadísticas
    print("\n" + "="*60)
    print("📊 Estadísticas:")
    print(f"   Imágenes procesadas: {total_predictions}")
    print(f"   Con detecciones: {correct_predictions}")
    print(f"   Sin detecciones: {total_predictions - correct_predictions}")
    if total_predictions > 0:
        detection_rate = (correct_predictions / total_predictions) * 100
        print(f"   Tasa de detección: {detection_rate:.1f}%")
    print("="*60)

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Probar modelo con imágenes de test')
    parser.add_argument('--model', type=str, default=None, help='Ruta al modelo')
    parser.add_argument('--conf', type=float, default=0.5, help='Umbral de confianza')
    
    args = parser.parse_args()
    
    test_on_images(args.model, args.conf)

