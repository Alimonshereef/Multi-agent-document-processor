from agents.supervisor import process_document
import json

with open("documents/samples.txt", "r", encoding="utf-8") as f:
    document = f.read()

result = process_document(document)

print("\n" + "=" * 50)
print("DOCUMENT PROCESSING RESULT")
print("=" * 50)

print(f"\nSTATUS:\n{result['status']}")

# Print data only if it exists
if "data" in result:
    print("\nDATA:")
    print(json.dumps(result["data"], indent=4))

# Print summary only if it exists
if "summary" in result:
    print("\nSUMMARY:")
    print(result["summary"])

# Print token statistics
if "token_stats" in result:
    print("\nTOKEN STATISTICS:")
    print(json.dumps(result["token_stats"], indent=4))

# Print reason if failed
if "reason" in result:
    print("\nREASON:")
    print(result["reason"])

# Print validation errors if any
if "errors" in result:
    print("\nERRORS:")
    print(result["errors"])