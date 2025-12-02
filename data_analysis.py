with open("life-expectancy.csv") as file:
    next(file)
    countries = []
    codes = []
    years = []
    life_exp = []

    
    for line in file:
    #for index, line in enumerate(file, start=1):
        line = line.strip()
        parts = line.split(",")
        country = parts[0]
        code = parts[1]
        year = int(parts[2])
        life_ex  = float(parts[3])
        countries.append(country)
        codes.append(code)
        years.append(year)
        life_exp.append(life_ex)
        max_life = max(life_exp)
        min_life = min(life_exp)
        max_index = life_exp.index(max_life)
        min_index = life_exp.index(min_life)
        max_year = years[max_index]
        min_year = years[min_index]
        max_country = countries [max_index]
        min_country = countries [min_index]
        

    y_interest = int(input("Enter the year of interest: "))
    print(f"\nThe overall max life expectancy is: {max_life} from {max_country} in {max_year}")
    print(f"The overall min life expectancy is: {min_life} from {min_country} in {min_year}")
    print(f"\nFor the year {y_interest}:")
    y_interest= [life_exp[i] for i in range(len(years)) if years[i] == y_interest]
    avg_life = sum(y_interest) / len(y_interest)
    print(f"The average life expectancy across all countries was {avg_life:.2f}")
    print(f"The max life expectancy was in {countries[life_exp.index(max(y_interest))]} with {max(y_interest)}")
    print(f"The min life expectancy was in {countries[life_exp.index(min(y_interest))]} with {min(y_interest)}")
    country_interest = input("Type in a country, the minimum, maximum, and average life expectancy for that country will show.if not interested type no: ")
    if country_interest.lower() == "no":
        print("Thank you!")
        exit()
    elif country_interest.lower() != "no":
       while country_interest.title() not in countries:

        print("This country does not exist in the data.")
        country_interest = input("Type in a country, the minimum, maximum, and average life expectancy for that country will show.if not interested type no: ")
       country_life = [life_exp[i] for i in range(len(countries)) if countries[i].lower() == country_interest.lower()]
       country_max = max(country_life)
       country_min = min(country_life)
       country_avg = sum(country_life) / len(country_life)
       print(f"For {country_interest}:")
       print(f"The maximum life expectancy was {country_max}")
       print(f"The minimum life expectancy was {country_min}")
       print(f"The average life expectancy was {country_avg:.2f}")

   


    
    #print(max_life)

    #y_interest = int(input("Enter the year of interest: "))
        



  #print(f"{index}. {item}")   