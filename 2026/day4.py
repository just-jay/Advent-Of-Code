class Solution:

	def validSplit(self,b,leng):
		pattern = ["?"] * leng
		
		for i in range(0,len(b),leng):
			chunk = b[i:i+leng]
			# print(i,leng,b[i:i+leng])
			for j in range(len(chunk)):
				if pattern[j] == "?":
					pattern[j] = chunk[j]
				if chunk[j] == '?':
					continue
				if chunk[j] != pattern[j]:
					return False

		# print(pattern)
		return True

	def part1(self,barcodes):
		total = 0
		for b in barcodes:
			for i in range(1,len(b)+1):
				#get every split of X
				# if the splis conflict, move to the next one 
				if self.validSplit(b,i):
					total += i
					break

		return total


barcodes = []
curr = ""
with open("input4.txt") as f:
	for l in f:
		line = l.strip()
		barcodes.append(line)
		curr += line

s = Solution()
# print(s.part1(barcodes)) #part1
print(s.part1([curr])) #part2 