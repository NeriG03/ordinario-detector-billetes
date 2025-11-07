"""
Script de entrenamiento para el detector de billetes mexicanos con YOLOv8
"""

from ultralytics import YOLO
from pathlib import Path
import torch

def train_model():
    """
    Entrena el modelo YOLOv8 para detectar billetes mexicanos
    """
    
    print("🚀 Iniciando entrenamiento del detector de billetes mexicanos\n")
    
    # Verificar si CUDA está disponible
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    print(f"💻 Dispositivo: {device}")
    if device == 'cuda':
        print(f"   GPU: {torch.cuda.get_device_name(0)}")
    print()
    
    # Cargar modelo pre-entrenado YOLOv8
    # Opciones: yolov8n.pt (nano), yolov8s.pt (small), yolov8m.pt (medium)
    # Para este caso, yolov8n es suficiente (rápido y ligero)
    model = YOLO('yolov8n.pt')
    
    # Configuración de hiperparámetros
    project_root = Path(__file__).parent.parent
    dataset_yaml = project_root / 'dataset.yaml'
    
    print("⚙️  Hiperparámetros:")
    print("   - Modelo base: YOLOv8n (nano)")
    print("   - Épocas: 100")
    print("   - Batch size: 16")
    print("   - Image size: 640")
    print("   - Optimizador: Adam")
    print()
    
    # Entrenar el modelo
    results = model.train(
        data=str(dataset_yaml),
        epochs=100,
        imgsz=640,
        batch=16,
        device=device,
        project=str(project_root / 'models'),
        name='billete_detector',
        patience=20,  # Early stopping
        save=True,
        plots=True,
        verbose=True,
        # Data augmentation
        hsv_h=0.015,
        hsv_s=0.7,
        hsv_v=0.4,
        degrees=10.0,
        translate=0.1,
        scale=0.5,
        flipud=0.5,
        fliplr=0.5,
        mosaic=1.0
    )
    
    print("\n✅ Entrenamiento completado!")
    print(f"📁 Modelo guardado en: {project_root / 'models' / 'billete_detector'}")
    
    # Evaluar el modelo
    print("\n📊 Evaluando el modelo...")
    metrics = model.val()
    
    print(f"\n📈 Resultados:")
    print(f"   - mAP50: {metrics.box.map50:.4f}")
    print(f"   - mAP50-95: {metrics.box.map:.4f}")
    print(f"   - Precisión: {metrics.box.mp:.4f}")
    print(f"   - Recall: {metrics.box.mr:.4f}")

if __name__ == "__main__":
    train_model()

