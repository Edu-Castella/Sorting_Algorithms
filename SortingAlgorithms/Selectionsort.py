from Graphics import init_graph, update_graph, end_graph
import random
import numpy as np

def Selectionsort(nums, bars):
    for i in range(len(nums)):
        min = i
        for j in range(i + 1, len(nums)):
            if nums[j] < nums[min]:
                min = j
        nums[min], nums[i] = nums[i], nums[min]
        update_graph(nums, bars, 0.0001)

def Selectionsort_numpy(nums, bars):
    for i in range(len(nums)):
        min = (np.argmin(nums[i:]) + i)
        nums[min], nums[i] = nums[i], nums[min]
        update_graph(nums, bars, 0.0001)


if __name__ == "__main__":
    n_nums = 10
    nums = random.sample(range(1, n_nums + 1), n_nums)
    fig, ax, bars = init_graph(nums)

    Selectionsort_numpy(nums, bars)

    end_graph(bars)