amount=3700
notes_1000=amount//1000
amount=amount%1000
notes_500=amount//500
amount=amount%500
notes_100=amount//100
change=amount%100
print("Notes of 1000:", notes_1000)
print("Notes of 500:", notes_500)
print("Notes of 100:", notes_100)
print("Change:", change)
