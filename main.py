logo = r'''
                         ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\\
                       .-------------.
                      /_______________\\
'''
print(logo)
user_data = {}
new_biders = True
while new_biders:
    key_input = input("Enter your name: ")
    value_input = input("Enter your Bid: ")
    user_data[key_input] = int(value_input)
    biders = input("Are there more bidders? Type 'yes' or 'no': ")
    if biders == "no":
        new_biders = False
    else:
        print("\n" * 100)
max_bid = max(user_data.values())
for name , bid in user_data.items():
    if bid == max_bid:
        print(f"The winner is {name} with a bid of ${max_bid}")



