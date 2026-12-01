class Solution():

	def press(self,curr,wiring):
		for i in range(1,len(curr[0])-1):
			if i in wiring:
				if curr[0][i] == ".":
					curr[0][i] == "#"
				else:
					curr[0][i] == "."

		return (curr[0],curr[1]+1) 


	def toggle(self,diagram,manual):
		wirings = manual[diagram]
		
		queue = [(diagram,0)]
		configured = False

		while not configured:
			curr = queue.pop(0)
			for w in wirings:
				temp = self.press(curr,w)
				if temp[0] == diagram:
					return curr[1]

	def part1(self):
		with open("input10.txt") as f:

			manual = {} # key:diagram , value:List of wirings

			#data parsing to make the manual 
			for lines in f:
				l = lines.strip().split()
				wirings = []
				for e in l:
					if "[" in e:
						diagram = e
					if "(" in e:
						nums = e[1:len(e)-1].split(",")

						temp = []
						for n in nums:
							temp += [int(n)]

						if diagram in manual:
							manual[diagram] = manual[diagram] + [temp]
						else:
							manual[diagram] = [temp]

			queue = []
			total = 0

			print("MANUAL: ", manual)

			for k in manual.keys():
				total += self.toggle(k, manual)

			print(total)

if __name__ == "__main__":
	s = Solution()

	s.part1()
