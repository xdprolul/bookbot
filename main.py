import sys
from stats import num_words,num_chars,sorted_chars

def main():
	if len(sys.argv) != 2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
	book = sys.argv[1]
	file_content = get_book_text(book)
	words = num_words(file_content)
	chars = num_chars(file_content)
	chars_sorted = sorted_chars(chars)
	print_report(book,words,chars_sorted)	

def get_book_text(filepath):
	with open(filepath) as f:
		file_content = f.read()
	return file_content

def print_report(book,words,chars_sorted):
	print("============ BOOKBOT ============")
	print(f'Analyzing book found at {book}...')
	print("----------- Word Count ----------")
	print(f'Found {words} total words')
	print("--------- Character Count -------")
	for item in chars_sorted:
		if not item["char"].isalpha():
			continue
		print(f'{item["char"]}: {item["num"]}')
	print("============= END ===============")

if __name__ == "__main__":
	main()
