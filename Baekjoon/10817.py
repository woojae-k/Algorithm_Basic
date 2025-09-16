# s = list(map(int, input().split()))
#
# if s[2]>=s[1] and s[2]>=s[0]:
#     print(s[2])
# elif s[1]>=s[2] and s[1]>=s[0]:
#     print(s[1])
# elif s[0]>=s[1] and s[0]>=s[2]:
#     print(s[0])

s = list(map(int, input().split()))
s.sort()
print(s[1])