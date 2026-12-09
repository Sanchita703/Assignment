d1 = {"name":"Sanchita Joshi", "class":"Business and data analytics","address":"Sanga","tutor":"Sikhar Shrestha"}

print(d1["name"])
print(d1.get("class"))
print(d1.get("rollno"))
print(d1.get("message",'Hello'))
d1["qualification"]="BIM Graduate"
d1["address"]="Kavre"
print(d1)
d1.update({"mothername":"Rita Joshi","working":"documentation officer"})
print(d1)
d1.pop("tutor")
d1.pop("ad",00)
print(d1)

