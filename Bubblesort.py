from Graphics import init_graph, update_graph, end_graph
import random


def Bubblesort(nums, bars):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] > nums[j]:
                nums[i], nums[j] = nums[j], nums[i]
                update_graph(nums, bars, 0.5)


if __name__ == "__main__":
    n_nums = 10
    nums = random.sample(range(1, n_nums + 1), n_nums)
    fig, ax, bars = init_graph(nums)

    Bubblesort(nums, bars)

    end_graph(bars)