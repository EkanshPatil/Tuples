details = []
for i in range(5):
    name = input("Enter the group name ")
    size = int(input("Enter the number of people in the group "))
    date = input("Enter the date of the event ")
    venue = input("Enter the venue of the event ")
    medal = input("Enter the type of medal you have recieved ")
    group_detail = (name,size,date,venue,medal)
    details.append(group_detail)

print(details)