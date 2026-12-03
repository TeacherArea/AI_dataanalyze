import numpy as np
from scipy import stats
import data

def analyze_prices() :
    prices = data.get_bike_pices()
    prices_average = np.mean(prices)
    prices_middle = np.median(prices)
    prices_mode = stats.mode(prices)
    return prices_average, prices_middle, prices_mode

def analyze_game_hour() :
    game_hours = data.get_game_times()
    game_hours_average = np.mean(game_hours)
    game_hours_middle = np.median(game_hours)
    game_hours_mode = stats.mode(game_hours)
    return game_hours, game_hours_average, game_hours_middle, game_hours_mode


def get_percentile(percentile):
    persons_age = data.get_persons_age()
    perc = np.percentile(persons_age, percentile)
    return perc
