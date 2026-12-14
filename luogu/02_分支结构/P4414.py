nums = sorted(map(int,input().split()))
mapping = {
    "A":nums[0],
    "B":nums[1],
    "C":nums[2]
}
order = input().strip()
ans = [str(mapping[ch]) for ch in order]
print(" ".join(ans))