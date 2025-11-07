"""
Script para verificar el estado del dataset
Muestra estadísticas sobre imágenes etiquetadas y distribución de clases
"""

import os
from pathlib import Path
from collections import Counter

def check_dataset():
    """
    Verifica el estado del dataset y muestra estadísticas
    """
    
    project_root = Path(__file__).parent.parent
    
    print("🔍 Verificando estado del dataset...\n")
    print("="*60)
    
    # Verificar imágenes sin etiquetar
    unlabeled_dir = project_root / 'dataset' / 'unlabeled_images'
    
    if unlabeled_dir.exists():
        image_extensions = ['.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG']
        
        total_images = 0
        labeled_images = 0
        
        for img_file in unlabeled_dir.iterdir():
            if img_file.suffix in image_extensions:
                total_images += 1
                label_file = img_file.with_suffix('.txt')
                if label_file.exists():
                    labeled_images += 1
        
        print("📁 Carpeta: unlabeled_images/")
        print(f"   Total imágenes: {total_images}")
        print(f"   Etiquetadas: {labeled_images}")
        print(f"   Sin etiquetar: {total_images - labeled_images}")
        
        if labeled_images > 0:
            progress = (labeled_images / total_images) * 100
            print(f"   Progreso: {progress:.1f}%")
            
            # Mostrar barra de progreso
            bar_length = 40
            filled = int(bar_length * labeled_images / total_images)
            bar = '█' * filled + '░' * (bar_length - filled)
            print(f"   [{bar}]")
        
        print()
    
    # Verificar dataset dividido (train/val/test)
    dataset_root = project_root / 'dataset'
    
    for split in ['train', 'val', 'test']:
        images_dir = dataset_root / 'images' / split
        labels_dir = dataset_root / 'labels' / split
        
        if images_dir.exists() and labels_dir.exists():
            images = list(images_dir.glob('*.[jJ][pP][gG]')) + \
                     list(images_dir.glob('*.[jJ][pP][eE][gG]')) + \
                     list(images_dir.glob('*.[pP][nN][gG]'))
            labels = list(labels_dir.glob('*.txt'))
            
            print(f"📊 Split: {split.upper()}")
            print(f"   Imágenes: {len(images)}")
            print(f"   Etiquetas: {len(labels)}")
            
            if len(images) > 0:
                # Analizar distribución de clases (según dataset.yaml)
                class_names = ['billetes-100', 'billetes-20', 'billetes-200', 'billetes-50']
                class_counts = Counter()
                total_boxes = 0
                
                for label_file in labels:
                    with open(label_file, 'r') as f:
                        lines = f.readlines()
                        for line in lines:
                            if line.strip():
                                class_id = int(line.split()[0])
                                class_counts[class_id] += 1
                                total_boxes += 1
                
                if total_boxes > 0:
                    print(f"   Total bounding boxes: {total_boxes}")
                    print(f"   Distribución por clase:")
                    for class_id, count in sorted(class_counts.items()):
                        class_name = class_names[class_id] if class_id < len(class_names) else f"clase-{class_id}"
                        percentage = (count / total_boxes) * 100
                        print(f"      {class_name}: {count} ({percentage:.1f}%)")
            
            print()
    
    # Verificar si el dataset está listo para entrenar
    print("="*60)
    
    train_images = dataset_root / 'images' / 'train'
    val_images = dataset_root / 'images' / 'val'
    
    if train_images.exists() and len(list(train_images.glob('*.[jJ][pP]*'))) > 0:
        print("✅ Dataset listo para entrenar!")
        print("\nSiguiente paso:")
        print("   python scripts/train.py")
    else:
        print("⚠️  Dataset no está listo todavía")
        print("\nPróximos pasos:")
        print("   1. Etiquetar las imágenes (ver GUIA_ETIQUETADO.md)")
        print("   2. Si usas LabelImg, ejecutar: python scripts/split_dataset.py")
        print("   3. Entrenar: python scripts/train.py")
    
    print("="*60)

if __name__ == "__main__":
    check_dataset()

