def city_country_formatting(city:str,country:str,population:int):
    formatted_location = city + ', ' + country + '- population ' + population
    return formatted_location.title()
