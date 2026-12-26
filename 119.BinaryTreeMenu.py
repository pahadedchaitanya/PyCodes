from DataStructures.Tree import BinaryTree

root = BinaryTree('Drinks')
hot = BinaryTree('Hot')
cold = BinaryTree('Cold')

root.addChild(hot)
root.addChild(cold)

tea = BinaryTree('Tea')
coffee = BinaryTree('Coffee')

hot.addChild(tea)
hot.addChild(coffee)

nonalc = BinaryTree('Non-Alcholic')
acl = BinaryTree('Alcholic')

cold.addChild(nonalc)
cold.addChild(acl)

print(root)
