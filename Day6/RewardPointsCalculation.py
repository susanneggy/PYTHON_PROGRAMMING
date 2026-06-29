class VISACard:
    def __init__(self, holder_name, card_number):
        self.holder_name = holder_name
        self.card_number = card_number

    def display_details(self):
        print(self.holder_name)
        print(self.card_number)

    def compute_reward_points(self, purchase_type, amount):
        return amount * 0.01


class HPVISACard(VISACard):
    def compute_reward_points(self, purchase_type, amount):
        points = amount * 0.01

        if purchase_type == "Fuel":
            points += 10

        return points


card_type = input("Enter Card Type: ")
holder_name = input("Enter Holder Name: ")
card_number = input("Enter Card Number: ")
amount = float(input("Enter Amount: "))
purchase_type = input("Enter Purchase Type: ")

if card_type == "VISA":
    card = VISACard(holder_name, card_number)
elif card_type == "HPVISA":
    card = HPVISACard(holder_name, card_number)
else:
    print("InvalidChoice")
    exit()

card.display_details()
reward = card.compute_reward_points(purchase_type, amount)
print(f"{reward:.2f}")