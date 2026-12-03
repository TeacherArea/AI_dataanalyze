import numpy

def create_data():
    data = numpy.random.uniform(0.0, 40.0, 50)
    return data

def get_bike_pices():
    bike_prices = [ 1200, 1100, 1200, 1300, 4500 ]
    return bike_prices

def get_game_times():
    game_hours = numpy.random.randint(0, 20, 50)
    #game_hours = numpy.append(game_hours, [67, 82])
    return game_hours

def get_waiting_times_better(mean, std, size):
    waiting_times = numpy.random.normal(mean, std, size)
    return waiting_times

def get_persons_age() :
    perons_age = numpy.random.randint(1, 90, 2000)
    return perons_age