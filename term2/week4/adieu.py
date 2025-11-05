import inflect
p = inflect.engine()
name_list = []
while True:
    try:
        name = input("name: ")
        name_list.append(name)
    except EOFError:
        print()
        break
output = p.join(name_list)
print(f"Adieu, adieu, to {output}")