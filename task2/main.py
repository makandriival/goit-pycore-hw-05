def generator_numbers(text):
    for word in text.split():
        try:
            yield float(word)
        except ValueError:
            continue

def sum_profit(text, func):
    return sum(func(text))

# if __name__ == "__main__":
#     # text = "The company made a profit of 1000 dollars in January, 2000 dollars in February, and 1500 dollars in March."
    # text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
    # total_profit = sum_profit(text, generator_numbers)
    # print("Total profit:", total_profit)