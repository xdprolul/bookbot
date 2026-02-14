def num_words(file_content):
	return len(file_content.split())

def num_chars(file_content):
	char_dict = {}
	for char in file_content:
		lowered = char.lower()
		if not lowered in char_dict:
			char_dict[lowered] = 1
		else:
			char_dict[lowered] += 1
	return char_dict

def sort_on(d):
	return d["num"]

def sorted_chars(char_dict):
	sorted_list = []
	for char in char_dict:
		sorted_list.append({"char": char, "num": char_dict[char]})
	sorted_list.sort(reverse=True, key=sort_on)	
	return sorted_list
