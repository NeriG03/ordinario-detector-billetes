"""
Script para dividir el dataset etiquetado en train/val/test
Útil si etiquetaste con LabelImg localmente
"""

import os
import shutil
import random
from pathlib import Path

def split_dataset(train_ratio=0.7, val_ratio=0.2, test_ratio=0.1, seed=42):
    """
    Divide el dataset en train/val/test
    
    Args:
        train_ratio: Proporción para entrenamiento (default: 0.7)
        val_ratio: Proporción para validación (default: 0.2)
        test_ratio: Proporción para prueba (default: 0.1)
        seed: Semilla para reproducibilidad
    """
    
    # Verificar que las proporciones sumen 1
    total = train_ratio + val_ratio + test_ratio
    if abs(total - 1.0) > 0.001:
        print(f"❌ Error: Las proporciones deben sumar 1.0 (actual: {total})")
        return
    
    project_root = Path(__file__).parent.parent
    unlabeled_dir = project_root / 'dataset' / 'unlabeled_images'
    
    if not unlabeled_dir.exists():
        print(f"❌ Error: No se encontró la carpeta {unlabeled_dir}")
        print("   Primero ejecuta: python scripts/prepare_images.py")
        return
    
    # Obtener todas las imágenes con sus etiquetas
    image_extensions = ['.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG']
    images = []
    
    for img_file in unlabeled_dir.iterdir():
        if img_file.suffix in image_extensions:
            # Verificar que existe la etiqueta correspondiente
            label_file = img_file.with_suffix('.txt')
            if label_file.exists():
                images.append(img_file.stem)  # Solo el nombre sin extensión
            else:
                print(f"⚠️  Advertencia: Imagen sin etiqueta - {img_file.name}")
    
    if len(images) == 0:
        print("❌ Error: No se encontraron imágenes etiquetadas")
        print("   Asegúrate de haber etiquetado las imágenes con LabelImg")
        return
    
    print(f"📊 Total de imágenes etiquetadas: {len(images)}")
    
    # Mezclar aleatoriamente
    random.seed(seed)
    random.shuffle(images)
    
    # Calcular tamaños de cada split
    total_images = len(images)
    train_size = int(total_images * train_ratio)
    val_size = int(total_images * val_ratio)
    test_size = total_images - train_size - val_size
    
    # Dividir
    train_images = images[:train_size]
    val_images = images[train_size:train_size + val_size]
    test_images = images[train_size + val_size:]
    
    print(f"\n📈 División del dataset:")
    print(f"   Train: {len(train_images)} imágenes ({len(train_images)/total_images*100:.1f}%)")
    print(f"   Val:   {len(val_images)} imágenes ({len(val_images)/total_images*100:.1f}%)")
    print(f"   Test:  {len(test_images)} imágenes ({len(test_images)/total_images*100:.1f}%)")
    
    # Crear carpetas de destino
    dataset_root = project_root / 'dataset'
    
    for split in ['train', 'val', 'test']:
        (dataset_root / 'images' / split).mkdir(parents=True, exist_ok=True)
        (dataset_root / 'labels' / split).mkdir(parents=True, exist_ok=True)
    
    # Función para copiar imágenes y etiquetas
    def copy_files(image_names, split_name):
        for img_name in image_names:
            # Buscar el archivo de imagen con cualquier extensión válida
            img_found = False
            for ext in image_extensions:
                img_file = unlabeled_dir / f"{img_name}{ext}"
                if img_file.exists():
                    # Copiar imagen
                    dest_img = dataset_root / 'images' / split_name / img_file.name
                    shutil.copy2(img_file, dest_img)
                    
                    # Copiar etiqueta
                    label_file = img_file.with_suffix('.txt')
                    dest_label = dataset_root / 'labels' / split_name / label_file.name
                    shutil.copy2(label_file, dest_label)
                    
                    img_found = True
                    break
            
            if not img_found:
                print(f"⚠️  No se encontró: {img_name}")
    
    print("\n📦 Copiando archivos...")
    copy_files(train_images, 'train')
    print(f"   ✅ Train completado")
    
    copy_files(val_images, 'val')
    print(f"   ✅ Val completado")
    
    copy_files(test_images, 'test')
    print(f"   ✅ Test completado")
    
    print("\n🎉 Dataset dividido exitosamente!")
    print(f"\n📁 Ubicación:")
    print(f"   {dataset_root / 'images'}")
    print(f"   {dataset_root / 'labels'}")
    
    # Verificar dataset.yaml
    dataset_yaml = project_root / 'dataset.yaml'
    if dataset_yaml.exists():
        print("\n✅ dataset.yaml ya existe y está listo")
    else:
        print("\n⚠️  Advertencia: No se encontró dataset.yaml")
    
    print("\n" + "="*60)
    print("Siguiente paso: Entrenar el modelo")
    print("Ejecuta: python scripts/train.py")
    print("="*60)

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Divide el dataset en train/val/test')
    parser.add_argument('--train', type=float, default=0.7, help='Proporción train (default: 0.7)')
    parser.add_argument('--val', type=float, default=0.2, help='Proporción val (default: 0.2)')
    parser.add_argument('--test', type=float, default=0.1, help='Proporción test (default: 0.1)')
    parser.add_argument('--seed', type=int, default=42, help='Semilla aleatoria (default: 42)')
    
    args = parser.parse_args()
    
    split_dataset(args.train, args.val, args.test, args.seed)

