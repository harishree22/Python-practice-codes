def add_item(item, list=[]):
    list.append(item)
    return list
print(add_item("me"))
print(add_item("you"))
print(add_item("us", ["they"]))
print(add_item("them"))