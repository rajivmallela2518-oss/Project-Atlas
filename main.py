score_groups = [[4, 6], [3, 2]]


results = []

for scores in score_groups:
   total = 0
   for score in scores:
        total += score

   results.append(total)

print(results)
