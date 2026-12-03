from diagram import show_histogram
import statistic

mean_prices, median_prices, mode_prices = statistic.analyze_prices()
game_hours, mean_game_hours, median_game_hours, mode_game_mode = statistic.analyze_game_hour()

"""
print("Cyklarans medelpris:", mean_prices)
print("\nCyklarnas medianpris:", median_prices)
print("\nCyklarnas typvärde:", mode_prices)
"""

print("Alla spelade timmmar:", game_hours)
print("Speltidens medel:", mean_game_hours)
print("\nSpeltidens median:", median_game_hours)
print("\nSpeltidens typvärde:", mode_game_mode)

show_histogram(game_hours)