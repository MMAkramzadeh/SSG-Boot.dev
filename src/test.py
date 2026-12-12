from textnode import extract_markdown_images, extract_markdown_links

text = "This is text with a [rick roll](https://i.imgur.com/aKaOqIh.gif) and [obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"

print(extract_markdown_links(text))

print("I Fucking Ran!")
