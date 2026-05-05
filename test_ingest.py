from app.ingest import load_structured_data, load_unstructured_data

print("Structured data:")
for item in load_structured_data():
    print(item)

print("\nUnstructured data:")
for item in load_unstructured_data():
    print(item)