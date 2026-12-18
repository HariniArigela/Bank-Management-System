
import mysql.connector

# Creating Bank Management System class
class BankManagementSystem:

    # Constructor
    def __init__(self):

        # Connecting Python with MySQL
        self.con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="123456",
            database="bank_db"
        )

        self.cur = self.con.cursor()

        print("Database connected successfully!")

    # Method 1: Create account
    def create_account(self):

        try:
            acc = input("Enter account number: ")
            name = input("Enter customer name: ")
            amount = float(input("Enter initial deposit: "))

            if amount < 0:
                print("Initial deposit cannot be negative!")
                return

            # Insert account details
            query = "INSERT INTO accounts VALUES (%s, %s, %s)"

            self.cur.execute(query, (acc, name, amount))

            # Store initial deposit transaction
            if amount > 0:
                query = """INSERT INTO transactions
                (account_no, transaction_type, amount, balance_after)
                VALUES (%s, %s, %s, %s)"""

                self.cur.execute(
                    query, (acc, "Initial Deposit", amount, amount)
                )

            # Save changes
            self.con.commit()

            print("Account created successfully!")

        except ValueError:
            self.con.rollback()
            print("Please enter a valid amount!")

        except mysql.connector.Error as e:
            self.con.rollback()
            print("Database error:", e)

    # Method 2: Check balance
    def check_balance(self):

        try:
            acc = input("Enter account number: ")

            query = "SELECT balance FROM accounts WHERE account_no=%s"

            self.cur.execute(query, (acc,))

            result = self.cur.fetchone()

            if result:
                print("Current Balance:", result[0])
            else:
                print("Account not found!")

        except mysql.connector.Error as e:
            print("Database error:", e)

    # Method 3: Deposit money
    def deposit(self):

        try:
            acc = input("Enter account number: ")
            amount = float(input("Enter deposit amount: "))

            if amount <= 0:
                print("Enter a positive amount!")
                return

            # Get current balance
            self.cur.execute(
                "SELECT balance FROM accounts WHERE account_no=%s",
                (acc,)
            )

            result = self.cur.fetchone()

            if result is None:
                print("Account not found!")
                return

            new_balance = float(result[0]) + amount

            # Update account balance
            self.cur.execute(
                "UPDATE accounts SET balance=%s WHERE account_no=%s",
                (new_balance, acc)
            )

            # Store transaction
            self.cur.execute(
                """INSERT INTO transactions
                (account_no, transaction_type, amount, balance_after)
                VALUES (%s, %s, %s, %s)""",
                (acc, "Deposit", amount, new_balance)
            )

            self.con.commit()

            print("Amount deposited successfully!")
            print("New Balance:", new_balance)

        except ValueError:
            self.con.rollback()
            print("Enter a valid amount!")

        except mysql.connector.Error as e:
            self.con.rollback()
            print("Database error:", e)

    # Method 4: Withdraw money
    def withdraw(self):

        try:
            acc = input("Enter account number: ")
            amount = float(input("Enter withdrawal amount: "))

            if amount <= 0:
                print("Enter a positive amount!")
                return

            # Get current balance
            self.cur.execute(
                "SELECT balance FROM accounts WHERE account_no=%s",
                (acc,)
            )

            result = self.cur.fetchone()

            if result is None:
                print("Account not found!")
                return

            balance = float(result[0])

            # Check available balance
            if amount > balance:
                print("Insufficient balance!")
                return

            new_balance = balance - amount

            # Update balance
            self.cur.execute(
                "UPDATE accounts SET balance=%s WHERE account_no=%s",
                (new_balance, acc)
            )

            # Store transaction
            self.cur.execute(
                """INSERT INTO transactions
                (account_no, transaction_type, amount, balance_after)
                VALUES (%s, %s, %s, %s)""",
                (acc, "Withdraw", amount, new_balance)
            )

            self.con.commit()

            print("Withdrawal successful!")
            print("Remaining Balance:", new_balance)

        except ValueError:
            self.con.rollback()
            print("Enter a valid amount!")

        except mysql.connector.Error as e:
            self.con.rollback()
            print("Database error:", e)

    # Method 5: Calculate simple interest
    def interest(self):

        try:
            acc = input("Enter account number: ")

            rate = float(input("Enter annual interest rate (%): "))
            time = float(input("Enter time in years: "))

            if rate <= 0 or time <= 0:
                print("Rate and time must be positive!")
                return

            # Get current balance
            self.cur.execute(
                "SELECT balance FROM accounts WHERE account_no=%s",
                (acc,)
            )

            result = self.cur.fetchone()

            if result is None:
                print("Account not found!")
                return

            balance = float(result[0])

            # Simple Interest formula
            si = (balance * rate * time) / 100

            new_balance = balance + si

            # Credit interest to account
            self.cur.execute(
                "UPDATE accounts SET balance=%s WHERE account_no=%s",
                (new_balance, acc)
            )

            # Store interest transaction
            self.cur.execute(
                """INSERT INTO transactions
                (account_no, transaction_type, amount, balance_after)
                VALUES (%s, %s, %s, %s)""",
                (acc, "Interest", si, new_balance)
            )

            self.con.commit()

            print("Interest credited successfully!")
            print("Interest Amount:", round(si, 2))
            print("New Balance:", round(new_balance, 2))

        except ValueError:
            self.con.rollback()
            print("Enter valid numbers!")

        except mysql.connector.Error as e:
            self.con.rollback()
            print("Database error:", e)

    # Method 6: Display transaction history
    def transaction_history(self):

        try:
            acc = input("Enter account number: ")

            self.cur.execute(
                """SELECT transaction_type, amount,
                transaction_date, balance_after
                FROM transactions
                WHERE account_no=%s
                ORDER BY transaction_id""",
                (acc,)
            )

            records = self.cur.fetchall()

            if not records:
                print("No transactions found!")
                return

            print("\n------ TRANSACTION HISTORY ------")

            for row in records:
                print("--------------------------------")
                print("Type:", row[0])
                print("Amount:", row[1])
                print("Date:", row[2])
                print("Balance:", row[3])

        except mysql.connector.Error as e:
            print("Database error:", e)

    # Method 7: Close database connection
    def close_connection(self):

        self.cur.close()
        self.con.close()

        print("Database connection closed!")


# Main program
try:

    bank = BankManagementSystem()

    while True:

        print("\n===== BANK MANAGEMENT SYSTEM =====")
        print("1. Create Account")
        print("2. Check Balance")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Calculate Interest")
        print("6. Transaction History")
        print("7. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                bank.create_account()

            elif choice == 2:
                bank.check_balance()

            elif choice == 3:
                bank.deposit()

            elif choice == 4:
                bank.withdraw()

            elif choice == 5:
                bank.interest()

            elif choice == 6:
                bank.transaction_history()

            elif choice == 7:
                bank.close_connection()
                print("Thank you for using our bank!")
                break

            else:
                print("Invalid choice! Select 1 to 7.")

        except ValueError:
            print("Please enter numbers only!")

except mysql.connector.Error as e:
    print("Unable to connect to database:", e)