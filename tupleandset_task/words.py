s1 = input("Sentence 1: ").lower()
s2 = input("Sentence 2: ").lower()

words1 = set(s1.split())
words2 = set(s2.split())

common = words1 & words2
all = words1 | words2
one = words1 ^ words2


c = len(common)
c1 = len(all)

print("Common words:", sorted(common))
print("All words:", sorted(all))
print("Only one sentence:", sorted(one))

counts = (c, c1)

common_count, all_count = counts

print(f"Counting Common words:{common_count}")
print(f"Counting all words:{all_count}")



 