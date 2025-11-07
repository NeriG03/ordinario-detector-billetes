"""
Script para detección en tiempo real de billetes mexicanos usando la cámara
"""

from ultralytics import YOLO
import cv2
from pathlib import Path
import sys

def detect_from_camera(model_path=None, confidence=0.5):
    """
    Detecta billetes mexicanos en tiempo real usando la cámara
    
    Args:
        model_path: Ruta al modelo entrenado. Si es None, usa el mejor modelo disponible
        confidence: Umbral de confianza para las detecciones (0-1)
    """
    
    project_root = Path(__file__).parent.parent
    
    # Cargar modelo
    if model_path is None:
        # Buscar el mejor modelo entrenado
        default_model = project_root / 'models' / 'billete_detector' / 'weights' / 'best.pt'
        if not default_model.exists():
            print("❌ Error: No se encontró el modelo entrenado")
            print(f"   Buscado en: {default_model}")
            print("\n💡 Primero debes entrenar el modelo ejecutando:")
            print("   python scripts/train.py")
            sys.exit(1)
        model_path = default_model
    
    print(f"📦 Cargando modelo desde: {model_path}")
    model = YOLO(str(model_path))
    
    # Configurar cámara
    print("📹 Iniciando cámara...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Error: No se pudo abrir la cámara")
        sys.exit(1)
    
    # Configurar resolución
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    
    print("✅ Cámara iniciada correctamente")
    print(f"🎯 Umbral de confianza: {confidence}")
    print("\n" + "="*60)
    print("Presiona 'q' para salir")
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
    
    frame_count = 0
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            print("❌ Error al leer frame de la cámara")
            break
        
        frame_count += 1
        
        # Realizar detección
        results = model(frame, conf=confidence, verbose=False)
        
        # Procesar resultados
        for result in results:
            boxes = result.boxes
            
            for box in boxes:
                # Obtener coordenadas
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
                
                # Obtener confianza y clase
                conf = float(box.conf[0])
                cls = int(box.cls[0])
                class_name_raw = model.names[cls]
                
                # WORKAROUND: Corregir la clase usando el diccionario
                class_name = class_correction.get(class_name_raw, class_name_raw)
                
                # Color según denominación
                color = colors.get(class_name, (255, 255, 255))
                
                # Dibujar bounding box
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 3)
                
                # Preparar etiqueta
                denomination = class_name.replace('billetes-', '$')
                label = f"{denomination} ({conf:.2f})"
                
                # Dibujar fondo para el texto
                (text_width, text_height), _ = cv2.getTextSize(
                    label, cv2.FONT_HERSHEY_SIMPLEX, 0.8, 2
                )
                cv2.rectangle(
                    frame,
                    (x1, y1 - text_height - 10),
                    (x1 + text_width, y1),
                    color,
                    -1
                )
                
                # Dibujar texto
                cv2.putText(
                    frame,
                    label,
                    (x1, y1 - 5),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (255, 255, 255),
                    2
                )
        
        # Mostrar FPS
        if frame_count > 10:
            cv2.putText(
                frame,
                f"FPS: {cap.get(cv2.CAP_PROP_FPS):.1f}",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )
        
        # Mostrar frame
        cv2.imshow('Detector de Billetes Mexicanos', frame)
        
        # Salir con 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    # Liberar recursos
    cap.release()
    cv2.destroyAllWindows()
    print("\n👋 Detección finalizada")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Detector de billetes mexicanos en tiempo real')
    parser.add_argument('--model', type=str, default=None, help='Ruta al modelo (default: mejor modelo entrenado)')
    parser.add_argument('--conf', type=float, default=0.5, help='Umbral de confianza (default: 0.5)')
    
    args = parser.parse_args()
    
    detect_from_camera(args.model, args.conf)

