student_data={'id1 ':
    { 'Name' : ["Sara"],
     "Class":['V'],
     "Subject_integration ": ["English,Math,Science"]
    },

    "id2":
    { 'Name' : ["David"],
     "Class":['V'],
     "Subject_integration ": ["English,Math,Science"]
    },

    "id3":
    { 'Name' : ["Sara"],
     "Class":['V'],
     "Subject_integration ": ["English,Math,Science"]
    },

    "id4":
    { 'Name' : ["Surya"],
     "Class":['V'],
     "Subject_integration ": ["English,Math,Science"]
    },
    }

result={}

for key,value in student_data.items():
    if value not in result.values():
        result[key] = value
    
print(result)