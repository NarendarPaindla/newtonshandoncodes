students=[
    {"id":1,"name":"rohit","course":"python","city":"hyderabad"},
    {"id":1,"name":"sharma","course":"python","city":"hyderabad"},
    {"id":1,"name":"varma","course":"python","city":"hyderabad"},
    {"id":2,"name":"Ravi","course":"java","city":"banglore"},
    {"id":3,"name":"john","course":"HTML","city":"chennai"}
]
# for s in students:
#     if  s["course"]=="python":
#             print(s)

result=[s for s in students if  s["course"]=="python" ]
print(result)