import json
import random
import string
from pathlib import Path


class Bank:
    """
    A simple banking system that manages account creation, deposits, withdrawals,
    detail viewing, updating, and deletion. Data is stored in a JSON file.
    """

    database = 'data.json'
    data = []

    def __init__(self):
        """
        Initialize the Bank class by loading existing data from the database file.
        If the file doesn't exist, it initializes an empty data list and creates the file.
        """
        try:
            if Path(Bank.database).exists():
                with open(Bank.database, 'r') as f:
                    Bank.data = json.load(f)
            else:
                Bank.data = []
                self.__update()
        except Exception as e:
            print(f"Exception Occurred during initialization: {e}")

    @staticmethod
    def __update():
        """
        Save the current bank data to the database file in JSON format.
        """
        with open(Bank.database, 'w') as f:
            json.dump(Bank.data, f, indent=4)

    @classmethod
    def __accountgenerate(cls):
        """
        Generate a random account number consisting of:
        - 3 uppercase letters
        - 3 digits
        - 1 special character
        Returns:
            str: The generated account number.
        """
        alphabets = random.choices(string.ascii_uppercase, k=3)
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*", k=1)
        acc_id = alphabets + num + spchar
        random.shuffle(acc_id)
        return "".join(acc_id)

    def createaccount(self, name, age, email, pin):
        """
        Create a new bank account.
        Args:
            name (str): Account holder's name.
            age (int): Account holder's age (must be 18+).
            email (str): Account holder's email address.
            pin (int/str): 4-digit PIN for account security.
        Returns:
            dict or str: Created account details or error message.
        """
        if age < 18 or len(str(pin)) != 4:
            return "Sorry, you cannot create an account. Age must be 18+ and PIN must be 4 digits."

        account_data = {
            "name": name,
            "age": age,
            "email": email,
            "pin": str(pin),
            "accountNo": self.__accountgenerate(),
            "balance": 0
        }
        Bank.data.append(account_data)
        self.__update()
        return account_data

    def depositmoney(self, accnum, pin, amount):
        """
        Deposit money into an account.
        Args:
            accnum (str): Account number.
            pin (str/int): Account PIN.
            amount (int): Amount to deposit (must be between 1 and 10000).
        Returns:
            str: Success or error message.
        """
        for user in Bank.data:
            if user['accountNo'] == accnum and user['pin'] == str(pin):
                if 0 < amount <= 10000:
                    user['balance'] += amount
                    self.__update()
                    return "Deposit successful"
                return "Amount must be between 1 and 10000"
        return "Account not found or invalid PIN"

    def withdraw(self, accnum, pin, amount):
        """
        Withdraw money from an account.
        Args:
            accnum (str): Account number.
            pin (str/int): Account PIN.
            amount (int): Amount to withdraw (must be positive and <= balance).
        Returns:
            str: Success or error message.
        """
        for user in Bank.data:
            if user['accountNo'] == accnum and user['pin'] == str(pin):
                if 0 < amount <= user['balance']:
                    user['balance'] -= amount
                    self.__update()
                    return "Withdrawal successful"
                return "Insufficient balance or invalid amount"
        return "Account not found or invalid PIN"

    def showdetails(self, accnum, pin):
        """
        Show account details.
        Args:
            accnum (str): Account number.
            pin (str/int): Account PIN.
        Returns:
            dict or str: Account details or error message.
        """
        for user in Bank.data:
            if user['accountNo'] == accnum and user['pin'] == str(pin):
                return user
        return "Account not found or invalid PIN"

    def updatedetails(self, accnum, pin, new_name=None, new_email=None, new_pin=None):
        """
        Update account details. Age, account number, and balance cannot be changed.
        Args:
            accnum (str): Account number.
            pin (str/int): Account PIN.
            new_name (str, optional): New name.
            new_email (str, optional): New email.
            new_pin (int/str, optional): New 4-digit PIN.
        Returns:
            str: Success or error message.
        """
        for user in Bank.data:
            if user['accountNo'] == accnum and user['pin'] == str(pin):
                if new_name:
                    user['name'] = new_name
                if new_email:
                    user['email'] = new_email
                if new_pin and len(str(new_pin)) == 4:
                    user['pin'] = str(new_pin)
                self.__update()
                return "Details updated successfully"
        return "Account not found or invalid PIN"

    def delete(self, accnum, pin):
        """
        Delete an account permanently.
        Args:
            accnum (str): Account number.
            pin (str/int): Account PIN.
        Returns:
            str: Success or error message.
        """
        for idx, user in enumerate(Bank.data):
            if user['accountNo'] == accnum and user['pin'] == str(pin):
                Bank.data.pop(idx)
                self.__update()
                return "Account deleted successfully"
        return "Account not found or invalid PIN"
