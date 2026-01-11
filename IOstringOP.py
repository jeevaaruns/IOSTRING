'''class IOstring:
    def __init__(self):
        self.str1=" "
    
    def get_string(self):
        self.str1=input('enter a string : ')

    def print_string(self):
        print('the result is : ',self.str1)

string1=IOstring()

string1.get_string()
string1.print_string()'''


'''class employee:
    def __init__(self):
        print('creating object')

    def __del__(self):
        print('calling destructor')
    
def creating_obj():
    print('making object.....')
    obj=employee()
    print('function end...')
    return obj

print('calling creating_obj function....')
obj=creating_obj()
print('program end....')'''



class pairofelements:
    def twosum(self,nums,target):
        lookup={}
        for i,num in enumerate(nums):
            if target-num in lookup:
                return (lookup[target-num],i)
            lookup[num]=i

value=int(input('enter your sum to search up: '))
print('index1=%d,index2=%d' % pairofelements().twosum((10,40,30,20,60,50),value))

    
        
    