class Rotation:
    def rotateString(self, s: str, goal: str) -> bool:
        seq = s

        while True:
            f = seq[0]
            seq = seq[1:] + f
            if seq == goal:
                return True
            if seq == s:
                break
            
        return False
def main():
    string = input("Enter the String: ")
    goal = input("Enter the goal: ")

    r = Rotation()
    if r.rotateString(string, goal):
        print("Goal Found")
    else:
        print("Goal Doesn't found")

main()



    
    
