class Solution():


	#count all the rotations going clockwise in a given square
	'''
	N . E      . N .
	.  .   ->  S   E
	S . SE     . SE .

	'''
	def helper2B(self,grid,N,E,S,SE): #part2
		rotationCount = 0
		sideL = S[0]-N[0] #side length

		for i in range(sideL):
			if grid[N[0]][N[1]+i] == "#" and grid[E[0]+i][E[1]] == "#" and grid[S[0]-i][S[1]] == "#" and grid[SE[0]][SE[1]-i] == "#":
				rotationCount += 1
			#worked with gpt to come up with a better idea: add/subtract i (our increment value) to the above instead of having to set
			# and unset values (this was mutaing in place values which had to be undone - not good!)
			#argued back and forth, GPT gave this as an option but not the recommendation lol
		return rotationCount


	'''
	count number of possible squares
	# ..  E
	. .
    .   .
	S     SE
	'''
	def helper(self,grid,i,j,rotate=False):
		count = 0
		N = [i,j]
		E = [i,j+1]
		S = [i+1,j]
		SE = [i+1,j+1]

		while SE[0] < len(grid) and SE[1] < len(grid):
			if rotate:
				count += self.helper2B(grid,N,E,S,SE) #part2
			elif grid[E[0]][E[1]] == "#" and grid[S[0]][S[1]] == "#" and grid[SE[0]][SE[1]] == "#":
				count += 1
			
			E[1] += 1
			S[0] += 1
			SE[0] += 1
			SE[1] += 1

		return count

	def part1(self,grid):
		total = 0
		for i in range(len(grid)):
			for j in range(len(grid)):
				if grid[i][j] == "#":
					total += self.helper(grid,i,j)
		return total

	def part2(self,grid):
		total = 0

		'''
		idea:
		1. generate every square (of ever size, at every start)
		2. for every square try every rotation of said square 
		'''
		total = 0
		for i in range(len(grid)):
			for j in range(len(grid)):
				total += self.helper(grid,i,j,rotate=True)
		return total

grid = []
with open("input3.txt") as f:
	#Make grid
	for i in f:
		line = []
		for j in i.strip():
			line.append(j)
		grid.append(line)

s = Solution()
print(s.part1(grid))
print(s.part2(grid))