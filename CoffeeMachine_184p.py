import os
import tkinter as tk
from decimal import Decimal, DecimalException
from tkinter import messagebox, simpledialog


class Coffee(tk.Tk):
    ADMIN_CODE = os.getenv("COFFEE_ADMIN_CODE", "1234")

    BODY = "#26333c"
    PANEL = "#354651"
    GOLD = "#f7bc65"

    def __init__(self):
        self.total_amount = 10
        self.total_amount_price = Decimal("5000")
        self.coffee_price = Decimal("300")
        self.put_price = Decimal("0")
        self.req_coffee_nums = 0
        self.remaining_price = Decimal("0")
        self.remaining_coffee_nums = 0
        self.balance = Decimal("0")

        super().__init__()
        self.title("CoffeeMachine · 커피 자판기")
        self.configure(bg=self.BODY)
        self.resizable(False, False)

        self.display = tk.StringVar(value="0원")
        self.product = tk.StringVar()
        self.inventory = tk.StringVar()
        self.status = tk.StringVar(value="돈을 넣고 구매 버튼을 누르세요.")
        self.tray = tk.StringVar(value="▼ 상품 배출구")
        self.quantity = tk.StringVar(value="1")

        self.build_screen()
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.refresh()

    def build_screen(self):
        body = tk.Frame(self, bg=self.BODY, padx=24, pady=20)
        body.pack(fill="both", expand=True)

        tk.Label(
            body, text="COFFEE", font=("Sans", 28, "bold"), bg=self.BODY, fg="#f6f2e8"
        ).pack(anchor="w")

        screen = tk.Frame(body, bg="#122322", padx=14, pady=10)
        screen.pack(fill="x", pady=10)
        tk.Label(screen, text="투입 잔액", bg="#122322", fg="#a8c8b9").pack(anchor="w")
        tk.Label(
            screen, textvariable=self.display, font=("Monospace", 24, "bold"),
            bg="#122322", fg="#9df6ba"
        ).pack(anchor="w")
        tk.Label(
            screen, textvariable=self.status, bg="#122322", fg="#d0e6d9",
            width=37, wraplength=315, anchor="w", justify="left"
        ).pack(fill="x")

        selection = tk.Frame(body, bg=self.PANEL, padx=10, pady=10)
        selection.pack(fill="x", pady=(0, 8))
        tk.Label(selection, textvariable=self.product, bg=self.PANEL, fg="white").pack(anchor="w")
        tk.Label(selection, textvariable=self.inventory, bg=self.PANEL, fg="white").pack(anchor="w")
        self.quantity_box = tk.Spinbox(selection, from_=1, to=self.total_amount, textvariable=self.quantity, width=4)
        self.quantity_box.pack(side="left")
        self.buy_button = tk.Button(selection, text="구매", command=self.buy, bg=self.GOLD)
        self.buy_button.pack(side="left", padx=8)

        coins = tk.LabelFrame(body, text="동전 투입구", bg=self.PANEL, fg="white", padx=8, pady=8)
        coins.pack(fill="x")

        for column, value in enumerate((10, 50, 100, 500, 1000)):
            coins.columnconfigure(column, weight=1)
            tk.Button(
                coins, text=self.won(value), command=lambda amount=value: self.insert_coin(Decimal(amount))
            ).grid(row=0, column=column, sticky="ew", padx=2)

        tk.Label(coins, text="투입 금액 직접 입력", bg=self.PANEL, fg="white").grid(
            row=1, column=0, columnspan=5, sticky="w", pady=(8, 2)
        )
        self.amount_entry = tk.Entry(coins, show="")
        self.amount_entry.grid(row=2, column=0, columnspan=4, sticky="ew", padx=2)
        self.amount_entry.bind("<Return>", lambda event: self.deposit())
        tk.Button(coins, text="투입", command=self.deposit, bg=self.GOLD).grid(
            row=2, column=4, sticky="ew", padx=2
        )

        tk.Label(
            body, textvariable=self.tray, bg="#151e25", fg="#f4dba7",
            font=("Sans", 13, "bold"), pady=14
        ).pack(fill="x", pady=10)

        controls = tk.Frame(body, bg=self.BODY)
        controls.pack(fill="x")
        tk.Button(controls, text="잔액 반환", command=self.refund).pack(side="left")
        tk.Button(controls, text="종료", command=self.close).pack(side="right")

    def won(self, amount):
        # 화면에 표시할 때만 원 단위로 반올림합니다.
        return f"{amount:,.0f}원"

    def check_amount(self):
        return self.total_amount, self.total_amount_price

    def info(self):
        stock, cash = self.check_amount()
        self.inventory.set(f"남은 커피 {stock}잔 · 자판기 보유금 {self.won(cash)}")
        return self.inventory.get()

    def refresh(self):
        self.display.set(self.won(self.balance))
        self.product.set(f"따뜻한 커피 · 한 잔 {self.won(self.coffee_price)}")
        self.info()
        self.buy_button.config(state=tk.NORMAL if self.total_amount else tk.DISABLED)
        self.quantity_box.config(to=max(1, self.total_amount))

    def read_amount(self, text):
        try:
            amount = Decimal(text.strip())
        except DecimalException:
            raise ValueError("금액을 숫자로 입력하세요.") from None

        if not amount.is_finite() or amount <= 0:
            raise ValueError("0보다 큰 금액을 입력하세요.")

        return amount

    def insert_coin(self, amount):

        self.balance += amount
        self.status.set(f"{self.won(amount)}을 투입했습니다.")
        self.refresh()

    def deposit(self):
        text = self.amount_entry.get().strip()

        if text == self.ADMIN_CODE:
            self.amount_entry.delete(0, tk.END)
            self.open_admin()
            return

        try:
            self.insert_coin(self.read_amount(text))
        except ValueError as error:
            self.status.set(str(error))
            return
        except DecimalException:
            self.status.set("처리할 수 없는 금액입니다.")
            return

        self.amount_entry.delete(0, tk.END)

    def requtest(self):
        """투입 잔액과 수량 입력란에서 현재 주문을 읽습니다."""
        try:
            cups = int(self.quantity.get())
        except ValueError:
            raise ValueError("수량을 정수로 입력하세요.") from None
        if cups < 1:
            raise ValueError("수량을 1잔 이상 입력하세요.")

        self.put_price = self.balance
        self.req_coffee_nums = cups
        return self.put_price, self.req_coffee_nums

    def get(self, put_price, coffee_nums):
        """커피를 판매하고 (배출 수량, 거스름돈)을 반환합니다."""
        amount = Decimal(put_price)
        if not amount.is_finite() or amount < 0:
            raise ValueError("투입 금액은 0 이상의 유한한 숫자여야 합니다.")
        if type(coffee_nums) is not int or coffee_nums < 1:
            raise ValueError("수량을 1잔 이상의 정수로 입력하세요.")

        stock, cash = self.check_amount()
        cups = min(coffee_nums, stock)
        if amount < self.coffee_price * cups:
            cups = int(amount // self.coffee_price)
        change = amount - self.coffee_price * cups

        if cups == 0 or change > cash:
            cups = 0
            change = amount
        else:
            self.total_amount_price = cash - change
            self.total_amount = stock - cups

        self.put_price = amount
        self.req_coffee_nums = coffee_nums
        self.remaining_price = change
        self.remaining_coffee_nums = cups
        return cups, change

    def buy(self):
        try:
            cups, change = self.get(*self.requtest())
        except ValueError as error:
            self.status.set(str(error))
            return
        except DecimalException:
            self.status.set("구매 금액을 처리할 수 없습니다.")
            return

        self.balance = Decimal("0")
        if cups:
            self.tray.set(f"▼ 상품 배출구 · 커피 {cups}잔")
            self.status.set(f"커피 {cups}잔이 나왔습니다. 거스름돈 {self.won(change)}")
        else:
            self.tray.set("▼ 상품 배출구")
            self.status.set(f"판매할 수 없어 {self.won(change)}을 반환했습니다.")
        self.quantity.set("1")
        self.refresh()

    def refund(self):

        returned = self.balance
        self.balance = Decimal("0")
        self.refresh()
        self.status.set(
            f"{self.won(returned)}을 반환했습니다."
            if returned
            else "반환할 잔액이 없습니다."
        )
        return returned

    def close(self):
        returned = self.refund()
        if returned:
            messagebox.showinfo(
                "종료", f"남은 {self.won(returned)}을 반환했습니다.", parent=self
            )
        self.destroy()

    def open_admin(self):
        window = tk.Toplevel(self)
        window.title("관리자 모드")
        window.transient(self)
        window.grab_set()
        account = tk.StringVar(master=window)

        def update_account():
            account.set(f"재고 {self.total_amount}잔 · 자판기 보유금 {self.won(self.total_amount_price)}")
            self.refresh()

        def restock():

            cups = simpledialog.askinteger(
                "재고 보충", "보충할 수량(잔)", minvalue=1, parent=window
            )
            if cups is not None:
                self.total_amount += cups
                update_account()

        def manage_cash(withdraw=False):

            action = "출금" if withdraw else "충전"
            text = simpledialog.askstring(action, f"{action}할 금액(원)", parent=window)
            if text is None:
                return

            try:
                amount = self.read_amount(text)
                if withdraw and amount > self.total_amount_price:
                    raise ValueError("자판기 보유금을 초과했습니다.")

                if withdraw:
                    self.total_amount_price -= amount
                else:
                    self.total_amount_price += amount
            except ValueError as error:
                messagebox.showerror("금액 오류", str(error), parent=window)
                return
            except DecimalException:
                messagebox.showerror("금액 오류", "처리할 수 없는 금액입니다.", parent=window)
                return

            update_account()

        tk.Label(window, textvariable=account, padx=20, pady=14).pack()

        for name, command in (
            ("재고 보충", restock),
            ("보유금 충전", manage_cash),
            ("보유금 출금", lambda: manage_cash(withdraw=True)),
            ("고객 모드로 돌아가기", window.destroy),
        ):
            tk.Button(window, text=name, command=command).pack(fill="x", padx=20, pady=4)

        update_account()


if __name__ == "__main__":
    Coffee().mainloop()
