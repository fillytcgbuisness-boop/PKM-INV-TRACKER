from hash_table import HashTable

table = HashTable()

# Add two different names with the same hash
table.insert("CAT", "First product")
table.insert("ACT", "Second product")

# Find their shared bucket
index = table.hash_function("CAT")

# Display the bucket contents
print("Bucket index:", index)
print("Bucket contents:", table.buckets[index])

table.insert("CAT", "Another CAT product")

print("Searching for CAT:", table.search("CAT"))
print("Searching for ACT:", table.search("ACT"))

