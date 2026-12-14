#Nested Loops

enviornments=["QA", "UAT"]
test_cases=["Login", "Registration", "Payment"]

for i in enviornments:
    for j in test_cases:
        print(i,":",j)


source_counts = [100, 200, 300, 400]
target_counts = [100, 200, 290, 400]

for i in range(len(source_counts)):

    if source_counts[i] == target_counts[i]:
        print("Record", i + 1, "- PASS")

    else:
        print("Record", i + 1, "- FAIL")
        print("Missing Records:", source_counts[i] - target_counts[i])