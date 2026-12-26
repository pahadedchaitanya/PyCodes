class Solution(object):
     def angleClock(self, hour, minutes):
          angle = abs((30*hour) - ((11*minutes)/2.0))
          if angle > 180:
               angle = 360 - angle
          return angle
hr = int(input("Enter the Hour hand position: "))
mint = int(input("Enter the Minute hand position: "))
obj = Solution()
ang = obj.angleClock(hr,mint)
print(ang)


