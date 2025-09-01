"""student_data = {'id1': 
   {'name': ['Sara'], 
    'class': ['V'], 
    'subject_integration': ['english, math, science']
   },
 'id2': 
  {'name': ['David'], 
    'class': ['V'], 
    'subject_integration':['english,math,science']
  },
  'id3':
  {'name':['sara'],
   'class':['V'],
   'subject_integration':['english,math,science']
   },
   'id4':
   {'name':['surya'],
    'class':['V'],
    'subject_integration':['english,math,science'],
    }
}
result={}
for key,value in student_data.items():
   if value not in result.values():
      result[key]=value
print(result)"""

"""Check the frequency
Outline:
Write a program to check the frequency of a value in a dictionary
- {'Codingal' : 2, 'is' : 2, 'best' : 2, 'for' : 2, 'Coding' : 1}."""

test_dict={'codingal':2,'is':2,'best':2,
           'for':2,'coding':1}
print("the original dictionary : "+ str(test_dict))
k=2
res=0
for key in test_dict:
    if test_dict:
        if test_dict[key]==k:
            res=res+1
print("Frequency of k is:"+str(res))