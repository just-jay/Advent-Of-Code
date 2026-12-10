class Solution():

	def part1(self,m):
		while len(m.keys()) > 1 :
			toRemove = []
			for k,v in m.items():
				if len(m[k]) <=2 : #if only 1 or 2 edges, its on the outer rim 
					toRemove.append(k)

			for i in toRemove:
				vals = m[i]
				m.pop(i)
				for v in vals:
					m[v].remove(i)
		return m.popitem()[0]






with open("input6.txt") as f:
	m = {} #dict version of a graph 
	for l in f:
		parts = l.strip().split("-")
		key = int(parts[0]) 
		vals = set(map(int, parts[1].split(",")))

		if key not in m.keys():
			m[key] = vals
		else:
			m[key] = m[key].union(vals)

		for v in vals:
			if v not in m.keys():
				m[v] = {key}
			else:
				m[v].add(key)


s = Solution()
print(s.part1(m))