from Graphics import init_graph, update_graph, end_graph
import random


def Insertionsort(nums, bars):
    for i in range(1, len(nums)):
        for j in range(i):
            if nums[i] < nums[j]:
                nums[i], nums[j] = nums[j], nums[i]
                update_graph(nums, bars, 0.0001)


if __name__ == "__main__":
    n_nums = 30
    nums = random.sample(range(1, n_nums + 1), n_nums)
    fig, ax, bars = init_graph(nums)

    Insertionsort(nums, bars)

    end_graph(bars)