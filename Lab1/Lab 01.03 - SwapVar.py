"""SwapVar"""

def convert_string_to_tuples(text_in):
    values = text_in.strip('()').split(', ')
    return tuple(map(float, values))


def swap_var(data):
    x, y = data
    return (y, x)


laongdao_data = convert_string_to_tuples(input())
print(swap_var(laongdao_data))
