line1 = ["⬜️","️⬜️","️⬜️"]
line2 = ["⬜️","⬜️","️⬜️"]
line3 = ["⬜️️","⬜️️","⬜️️"]
map = [line1, line2, line3]
print("Hiding your treasure! X marks the spot.")
position = input("Where do you want to hide the treasure?")

letter_1 = position [0].lower()
abc = ["a","b","c"]
letter_index = abc .index(letter_1)

letter_2 = position [1]
number_index = int (position[1])-1

map [number_index] [letter_index] = 'X'

print(f"{line1}\n{line2}\n{line3}")