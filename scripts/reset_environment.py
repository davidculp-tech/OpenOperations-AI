import os
import shutil
from pathlib import Path

def reset_sovereign_env():
    """
    Resets the OpenOperations-AI environment by clearing processed 
    data and the local database.
    """
    # 1. Define Paths
    base_dir = Path(__file__).parent.parent
    ingestion_zone = base_dir / "data" / "ingestion_zone"
    database_file = base_dir / "data" / "database.db"
    
    print("--- [!] STARTING SOVEREIGN RESET ---")

    # 2. Clear Ingestion Zone
    if ingestion_zone.exists():
        print(f"[*] Clearing files in: {ingestion_zone}")
        for filename in os.listdir(ingestion_zone):
            file_path = ingestion_zone / filename
            try:
                if os.path.isfile(file_path) or os.path.is_link(file_path):
                    os.unlink(file_path)
                elif os.path.isdir(file_path):
                    shutil.rmtree(file_path)
            except Exception as e:
                print(f"[X] Failed to delete {file_path}. Reason: {e}")
    
    # 3. Wipe Database
    if database_file.exists():
        print(f"[*] Deleting local database: {database_file}")
        try:
            os.remove(database_file)
        except Exception as e:
            print(f"[X] Failed to delete database. Reason: {e}")

    print("--- [!] RESET COMPLETE: ENVIRONMENT CLEAN ---")

if __name__ == "__main__":
    reset_sovereign_env()