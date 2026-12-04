class Soluiton:
    def Watermelon(self,n:int) ->str:
        if n > 2 and n % 2==0:
            return "YES"
 
        return "NO"
 
def Solve():
    n = int(input().strip())
    
    object = Soluiton()
    print(object.Watermelon(n))
    
    
if __name__ == "__main__":
    Solve()
 
 