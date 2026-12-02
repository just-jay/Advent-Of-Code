from collections import Counter

class Solution:
	def part1(self, chars):
		dist = 0 
		cols = "roygbv"
		idx = 0
		for c in chars:

			#if we jump to same number
			if cols[idx] == c:
				dist += 6
				continue

			#while you are searching
			while cols[idx] != c:
				idx += 1
				dist += 1
				if idx > 5: #if we loop around, loop 
					idx = 0
		return dist


	def part2(self,chars):
		c = Counter(chars) #count occurences of each color

		#build a new string "sorted" to the longest possible route
		s = list(("r"*c["r"]) + ("v"*c["v"]) + ("b"*c["b"]) + ("g"*c["g"]) + ("y"*c["y"]) + ("o"*c["o"])) 
		return self.part1(s)


with open("input2.txt") as f:
	chars = list(f.read())
	
	s = Solution()
	print(s.part1(chars))
	print(s.part2(chars))