
with open('input2.txt', 'r') as f_in:
    n = int(f_in.readline())  
    days = list(map(int, f_in.read().split()))

weeks_workdays = []
current_streak = 0

for day in days:
    if day == 1:
        current_streak += 1
    else:
        if current_streak > 0:
            weeks_workdays.append(current_streak)
            current_streak = 0

if current_streak > 0:
    weeks_workdays.append(current_streak)

with open('output2.txt', 'w') as f_out:
    f_out.write(str(len(weeks_workdays)) + '\n')
    f_out.write(' '.join(map(str, weeks_workdays)) + '\n')
