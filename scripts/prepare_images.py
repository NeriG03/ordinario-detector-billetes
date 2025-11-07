"""
Script para preparar imágenes de billetes para el proceso de etiquetado
Organiza todas las imágenes en una carpeta única con nombres descriptivos
"""

import os
import shutil
from pathlib import Path

def prepare_images_for_labeling():
    """
    Copia todas las imágenes de billetes a una carpeta única
    con nombres descriptivos que incluyen la denominación
    """
    
    # Directorio raíz del proyecto
    project_root = Path(__file__).parent.parent
    
    # Carpetas de billetes
    billete_folders = [
        'billetes-20',
        'billetes-50',
        'billetes-100',
        'billetes-200'
    ]
    
    # Crear carpeta para imágenes sin etiquetar
    unlabeled_dir = project_root / 'dataset' / 'unlabeled_images'
    unlabeled_dir.mkdir(parents=True, exist_ok=True)
    
    print("📁 Preparando imágenes para etiquetado...")
    print(f"Destino: {unlabeled_dir}\n")
    
    total_images = 0
    
    for folder in billete_folders:
        folder_path = project_root / folder
        
        if not folder_path.exists():
            print(f"⚠️  Carpeta no encontrada: {folder}")
            continue
        
        # Extraer denominación
        denomination = folder.replace('billetes-', '')
        
        # Obtener todas las imágenes
        image_extensions = ['*.jpg', '*.jpeg', '*.png', '*.JPG', '*.JPEG', '*.PNG']
        images = []
        for ext in image_extensions:
            images.extend(folder_path.glob(ext))
        
        print(f"💵 Procesando billetes de ${denomination}...")
        print(f"   Encontradas: {len(images)} imágenes")
        
        # Copiar imágenes con nuevo nombre
        for idx, img_path in enumerate(images, 1):
            # Nuevo nombre descriptivo
            extension = img_path.suffix
            new_name = f"billete_{denomination}_{idx:03d}{extension}"
            dest_path = unlabeled_dir / new_name
            
            # Copiar imagen
            shutil.copy2(img_path, dest_path)
            total_images += 1
        
        print(f"   ✅ Copiadas exitosamente\n")
    
    print(f"🎉 Total de imágenes preparadas: {total_images}")
    print(f"📍 Ubicación: {unlabeled_dir}")
    print("\n" + "="*60)
    print("Siguiente paso: Etiquetar las imágenes")
    print("="*60)

if __name__ == "__main__":
    prepare_images_for_labeling()

