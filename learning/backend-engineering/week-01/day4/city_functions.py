def city_country_formatting(city:str,country:str,population:int=0):
    if population:
        formatted_location =f"{city}, {country} -population {population}"
    else:
        formatted_location = city + ', ' + country 
    return formatted_location.title()
