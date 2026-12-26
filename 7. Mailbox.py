def main():
	filevar = open("mbox-short.txt")
	count = 0
	
	for lines in filevar:
		lines = lines.rstrip()
		words = lines.split()
		
		if len(words) < 3 or words[0] != "From":
			continue
		print(words[1])
		count+=1
main()
