import os
import numpy as np
from sort import bubble_sort
import matplotlib.pyplot as plt
from load_data import load_data

def main():
    data = load_data('activity.csv')
    power_W = data['PowerOriginal']
    print(power_W)
    sorted_power_W = bubble_sort(power_W)
    print(sorted_power_W[::-1])

    t= np.arange (1, 1805, 1)

    plt.plot(t, sorted_power_W)
    plt.xlabel("t")
    plt.ylabel("W")
    
    os.makedirs("figures", exist_ok=True)
    plt.savefig("figures/sorted_power.png", dpi = 300)
    
    
    plt.show()






if __name__ == "__main__":
    main()
