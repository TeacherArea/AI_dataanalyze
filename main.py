from diagram import show_histogram
import statistic
import data
"""
# medelvärde, median och typvärde
mean_prices, median_prices, mode_prices = statistic.analyze_prices()

print("Cyklarans medelpris:", mean_prices)
print("\nCyklarnas medianpris:", median_prices)
print("\nCyklarnas typvärde:", mode_prices)
"""

"""
# antal timmar spelande
game_hours, mean_game_hours, median_game_hours, mode_game_mode = statistic.analyze_game_hour()

print("Alla spelade timmmar:", game_hours)
print("Speltidens medel:", mean_game_hours)
print("\nSpeltidens median:", median_game_hours)
print("\nSpeltidens typvärde:", mode_game_mode)

show_histogram(game_hours)
"""

"""
# standardavikelse
datalist1 = data.get_waiting_times(15, 3, 200)
print(datalist1)
show_histogram(datalist1)

datalist2 = data.get_waiting_times(15, 20, 200)
print(datalist2)
show_histogram(datalist2)
"""

"""
# percentil
Något måste du göra ...

"""

print(statistic.get_percentile())