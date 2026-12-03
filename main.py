from data import create_data
from diagram import show_histogram

import data as d

print(d.enNyMetod())

analyze_data = create_data()
print("\nAntal värden i metoden create:data():", len(analyze_data))
print("\n\nFörsta tio värdena: ", analyze_data[:10])
print("\n\nAlla värden: ", analyze_data)
show_histogram(analyze_data)
print("\nDenna text dyker inte upp i ditt CLI förrän histogrammet är avslutat.\nTecknet \\n används för att byta en rad innuti funktionen print().\n")