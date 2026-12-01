class Solution():

	def part1(self):
		with open("input8.txt") as f:
			for lines in f:
				l = lines.strip()
				print(l)


if __name__ == "__main__":
	s = Solution()
	s.part1()