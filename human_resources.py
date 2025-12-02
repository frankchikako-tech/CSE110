with open("hr_system.txt") as file:
    next(file)  
    for line in file:
        line = line.strip()
        parts = line.split(" ")
        name = parts[0]
        ID = parts[1]
        title = parts[2]
        salary = float(parts[3])
        paycheck = salary/24
        if title.lower() == "engineer":
            paycheck = paycheck + 1000
        print(f"{name} (ID: {ID}), {title} - ${paycheck:.2f}")
