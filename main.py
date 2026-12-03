from summarizer import summarizer_text
print("==============================")
print("   RESEARCH SUMMARIZER")
print("==============================")

print("1. Summarize Document")
print("2. Exit")

choice = input("Enter your choice: ")

if choice == "1":

    path = input("Enter document path: ")

    try:
        with open(path, "r", encoding="utf-8") as file:
            content = file.read()
        if not comtent.strip():
            print("The document is empty.")
        else:
            summary = summarizer_text(content)

            print("\n========== SUMMARY ==========")
            print(summary)

    except FileNotFoundError:
        print("File not found!")

elif choice == "2":
    print("Goodbye!")

else:
    print("Invalid choice!")
with open("output/summary.txt", "w", encoding="utf-8") as output_file:
    output_file.write(summary)

print("\nSummary saved successfully!")