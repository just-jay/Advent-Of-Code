from collections import Counter

class Solution():
	d = Counter() #counter object, counts occurrneces in a list 
	with open("input1") as f:
		for l in f:
			d.update([int(l)]) #needs to be iterable 

	def partOne(self):	
		sortedMap = sorted(self.d.items() ,key=lambda x: x[1], reverse=True)	
		return(sortedMap[0][0] * sortedMap[1][0] * sortedMap[2][0])

	def partTwo(self):
		sortedMap = sorted(self.d.items() ,key=lambda x: x[1])	
		return(sortedMap[0][0] * sortedMap[1][0] * sortedMap[2][0])

s = Solution()
print(s.partOne())
print(s.partTwo())


'''
Original code to make the dict

with open("input1") as f:
	for l in f:
		ID = int(l)
		if ID in d.keys():
			d[ID] += 1
		else:
			d[ID] = 1
'''