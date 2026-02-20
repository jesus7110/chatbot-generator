import sys
from pathlib import Path
import json

# Add project root to sys.path so we can import src.models
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.models import fileModel

def run_tests():
    print("--- Starting fileModel Tests ---\n")
    
    # 1. get list of all files (file id and file name, file description)
    print("1. get_all_files():")
    all_files = fileModel.get_all_files()
    print(json.dumps(all_files, indent=2))
    print("\n")
    
    # 2. get file using file id (Let's get file ID 1 assuming the dummy data script was run)
    print("2. get_file_by_id(1):")
    file_id_1 = fileModel.get_file_by_id(1)
    if file_id_1:
        print(json.dumps(file_id_1, indent=2))
    else:
        print("Record with ID 1 not found.")
    print("\n")
    
    # 3. get file using file name (Assuming 'Quarterly_Report_Q1.pdf' exists)
    print("3. get_file_by_name('Quarterly_Report_Q1.pdf'):")
    file_by_name = fileModel.get_file_by_name('Quarterly_Report_Q1.pdf')
    if file_by_name:
        print(json.dumps(file_by_name, indent=2))
    else:
         print("Record with name 'Quarterly_Report_Q1.pdf' not found.")
    print("\n")
    
    # 4. create file
    print("4. create_file(...):")
    new_file_id = fileModel.create_file(
        name="New_Test_File.txt",
        path="/storage/test/New_Test_File.txt",
        description="A newly created test file.",
        source="Test Script",
        metadata='{"test": true}'
    )
    print(f"Created new file with ID: {new_file_id}")
    print("Confirming creation by fetching the file:")
    print(json.dumps(fileModel.get_file_by_id(new_file_id), indent=2))
    print("\n")
    
    # 5. update file (name, path, description)
    print(f"5. update_file({new_file_id}, ...):")
    update_success = fileModel.update_file(
        file_id=new_file_id, 
        name="Updated_Test_File.txt",
        description="The description was updated."
        # path is kept the same intentionally to test partial updates
    )
    print(f"Update successful? {update_success}")
    print("Confirming update by fetching the file:")
    print(json.dumps(fileModel.get_file_by_id(new_file_id), indent=2))
    print("\n")
    
    # 6. delete file
    print(f"6. delete_file({new_file_id}):")
    delete_success = fileModel.delete_file(new_file_id)
    print(f"Delete successful? {delete_success}")
    all_files_after_delete = fileModel.get_all_files()
    deleted_still_exists = any(f['id'] == new_file_id for f in all_files_after_delete)
    print(f"Does the deleted file still appear in get_all_files? {deleted_still_exists}")
    print("\n--- Tests Completed ---")

if __name__ == "__main__":
    run_tests()
