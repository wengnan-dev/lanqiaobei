total_electron = int(input())
expense = None

if total_electron <= 150:
    expense = total_electron * 0.4463
elif total_electron <= 400:
    expense = 150 * 0.4463 + (total_electron - 150) * 0.4663
else:
    expense = 150 * 0.4463 + (400 - 150) * 0.4663 + (total_electron - 400) * 0.5663

print(f"{expense:.1f}")