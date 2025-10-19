import random
from Graphics import init_graph, update_graph, end_graph


def Quicksort(nums, l_index, h_index, bars):
    i, pivot = l_index - 1, h_index

    if h_index <= l_index:
        return
    for j in range(l_index, h_index):
        if nums[j] <= nums[pivot]:
            i += 1
            nums[i], nums[j] = nums[j], nums[i]
            j += 1
        else:
            j += 1
        update_graph(nums, bars, 0.00001)
    nums[i + 1], nums[pivot] = nums[pivot], nums[i + 1]
    pivot = i + 1
    update_graph(nums, bars, 0.00001)

    Quicksort(nums, l_index, pivot - 1, bars)
    Quicksort(nums, pivot + 1, h_index, bars)





if __name__ == "__main__":
    n_nums = 50
    nums = random.sample(range(1, n_nums + 1), n_nums)
    fig, ax, bars = init_graph(nums)

    Quicksort(nums, 0, n_nums - 1, bars)

    end_graph(bars)

