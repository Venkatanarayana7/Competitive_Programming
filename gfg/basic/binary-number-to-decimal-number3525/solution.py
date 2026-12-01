class Solution:
	def binaryToDecimal(self, b):
		# code here
		digits = list(b)
		val = 0
		bnum = digits[::-1]
		for  index, item in enumerate(bnum):
		    val += int(item) * (2**(index))
		return val