def return_two_vals(given_list):
    sum_val = sum(given_list)
    average = sum_val/len(given_list)
    return (sum_val, average)


given_list = [2,1,93,23,4,7,8]
sum_val , average = return_two_vals(given_list)
print(f"Sum: {sum_val}, Average: {average:.2f}")