import diagram
from data import create_data
from diagram import show_histogram

data_list = create_data()

print("Hur många värden som finns i res:", len(data_list))
print("Första tio värdena:", data_list[:10])

analyze_data = create_data()
print("Antal värden:", len(analyze_data))
print("Första tio värdena:", analyze_data[:10])
show_histogram(analyze_data)