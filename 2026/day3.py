class Solution():

	'''
	count number of possible squares

	# E
	S SE
	'''
	def helper(self,grid,i,j):
		count = 0
		E = [i,j+1]
		S = [i+1,j]
		SE = [i+1,j+1]

		while SE[0] < len(grid) and SE[1] < len(grid):
			# print(i,j,"#")
			# print(E[0],E[1],grid[E[0]][E[1]])
			# print(S[0],S[1],grid[S[0]][S[1]])
			# print(SE[0],SE[1],grid[SE[0]][SE[1]])
			# print("---")
			if grid[E[0]][E[1]] == "#" and grid[S[0]][S[1]] == "#" and grid[SE[0]][SE[1]] == "#":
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
					# print(self.helper(grid,i,j))
		return total


grid = []
with open("input3.txt") as f:
	#Make grid
	for i in f:
		line = []
		for j in i.strip():
			line.append(j)
		grid.append(line)

#Print grid
# for i in grid:
# 	print(i)

s = Solution()
print(s.part1(grid))