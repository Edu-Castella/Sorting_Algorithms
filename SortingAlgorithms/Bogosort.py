import random
from Graphics import init_graph, update_graph, end_graph




def is_sorted(nums):
    return all(nums[i] <= nums[i + 1] for i in range(len(nums) - 1))


def Bogosort(nums, bars):
    flag = True
    while flag:
        random.shuffle(nums)
        update_graph(nums, bars, 0.0001)
        if is_sorted(nums):
            flag = False



if __name__ == "__main__":
    n_nums = 3
    nums = random.sample(range(1, n_nums + 1), n_nums)
    fig, ax, bars = init_graph(nums)

    Bogosort(nums, bars)

    end_graph(bars)



