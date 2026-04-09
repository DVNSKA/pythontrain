import json 
str1='''{
  "user": {
    "id": 101,
    "name": "Abhiram",
    "skills": ["DevOps", "AWS", "AI"],
    "address": {
      "city": "Chennai",
      "pincode": 600001
    }
  }
}'''

json1=json.loads(str1)
print(json1)
print(json1['user']['name'])
print(type(json1))
str2=json.dumps(json1)
print(str2)
print(type(str2))