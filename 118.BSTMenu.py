from DataStructures.Tree import *

bstobj = BST(None)

insertNode(bstobj, 70)
insertNode(bstobj, 50)
insertNode(bstobj, 90)
insertNode(bstobj, 30)
insertNode(bstobj, 60)
insertNode(bstobj, 80)
insertNode(bstobj, 100)
insertNode(bstobj, 20)
insertNode(bstobj, 40)

preOrderTraversal(bstobj)
print()
postOrderTraversal(bstobj)
print()
inOrderTraversal(bstobj)
