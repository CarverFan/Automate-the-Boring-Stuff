# inventory.py - page 120

stuff = {'rope': 1, 'torch': 6, 'gold coin': 42, 'dagger': 1, 'arrow': 12}


def displayInventory(inventory):
    print("Inventory:")
    item_total = 0
    for k, v in inventory.items():
        print('{1} {0}'.format(k, v))
        item_total = item_total + v
    print("Total number of items: {0}".format(str(item_total)))


displayInventory(stuff)
