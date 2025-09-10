list1 = list(map(int, input("Enter numbers for list1 (space-separated): ").split()))
list2 = list(map(int, input("Enter numbers for list2 (space-separated): ").split()))

merged_list = sorted(list1 + list2)

print("Merged and Sorted List:", merged_list)
print("Smallest Element:", merged_list[0])
print("Largest Element:", merged_list[-1])



birthdays = {
   " Albert Einstein": "03/14/1879",
    "Benjamin Franklin": "01/17/1706",
    "Ada Lovelace": "12/10/1815"
}

name = input("Enter a name: ")
print(birthdays.get(name, "Sorry, not found"))

sample_dict = {
    "name": "Kelly",
    "age": 25,
    "salary": 8000,
    "city": "New york"
}

keys = ["name", "salary"]

new_dict = {k: sample_dict[k] for k in keys}

print(new_dict)
