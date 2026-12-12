from textnode import TextNode, TextType, split_nodes_delimiter

node1 = TextNode("This is our Text with a `Code Block` inside it", TextType.TEXT)

print(split_nodes_delimiter([node1], "`", TextType.CODE))

print("I Fucking Ran!")
