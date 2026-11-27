
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog


class Shopping:
    def __init__(self, root):
        self.root = root
        self.root.title("Online Shopping Management System")

        self.width = self.root.winfo_screenwidth()
        self.height = self.root.winfo_screenheight()
        self.root.geometry(f"{self.width}x{self.height}+0+0")

        # Temporary Data Storage (No SQL)
        self.products = [
            {"id": 1, "name": "Laptop", "category": "Electronics",
             "price": 55000, "stock": 10},
            {"id": 2, "name": "Mobile", "category": "Electronics",
             "price": 25000, "stock": 15},
            {"id": 3, "name": "Headphone", "category": "Accessories",
             "price": 1500, "stock": 20},
            {"id": 4, "name": "Shoes", "category": "Fashion",
             "price": 2000, "stock": 12}
        ]

        self.cart = []
        self.orders = []
        self.next_id = 5
        self.next_order_id = 1

        # Title
        title = tk.Label(
            self.root,
            text="ONLINE SHOPPING MANAGEMENT SYSTEM",
            bg="light blue",
            bd=5,
            relief="raised",
            font=("Arial", 30, "bold")
        )
        title.pack(side="top", fill="x")

        # Notebook
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.productFrame = tk.Frame(self.notebook, bg="#e6f2ff")
        self.cartFrame = tk.Frame(self.notebook, bg="#e6ffe6")
        self.orderFrame = tk.Frame(self.notebook, bg="#fff0e6")

        self.notebook.add(self.productFrame, text="Product Management")
        self.notebook.add(self.cartFrame, text="Shopping Cart")
        self.notebook.add(self.orderFrame, text="Order Management")

        self.productUI()
        self.cartUI()
        self.orderUI()

        self.showProducts()

    # ---------------- PRODUCT MANAGEMENT ----------------

    def productUI(self):
        left = tk.LabelFrame(
            self.productFrame,
            text="Add New Product",
            font=("Arial", 18, "bold"),
            bg="#e6f2ff",
            padx=20,
            pady=20
        )
        left.pack(side="left", fill="y", padx=20, pady=20)

        tk.Label(
            left, text="Product Name:",
            bg="#e6f2ff", font=("Arial", 13, "bold")
        ).grid(row=0, column=0, pady=15)

        self.pname = tk.Entry(left, font=("Arial", 13), width=20)
        self.pname.grid(row=0, column=1, pady=15)

        tk.Label(
            left, text="Category:",
            bg="#e6f2ff", font=("Arial", 13, "bold")
        ).grid(row=1, column=0, pady=15)

        self.pcategory = tk.Entry(left, font=("Arial", 13), width=20)
        self.pcategory.grid(row=1, column=1, pady=15)

        tk.Label(
            left, text="Price:",
            bg="#e6f2ff", font=("Arial", 13, "bold")
        ).grid(row=2, column=0, pady=15)

        self.pprice = tk.Entry(left, font=("Arial", 13), width=20)
        self.pprice.grid(row=2, column=1, pady=15)

        tk.Label(
            left, text="Stock:",
            bg="#e6f2ff", font=("Arial", 13, "bold")
        ).grid(row=3, column=0, pady=15)

        self.pstock = tk.Entry(left, font=("Arial", 13), width=20)
        self.pstock.grid(row=3, column=1, pady=15)

        tk.Button(
            left, text="Add Product",
            command=self.addProduct,
            font=("Arial", 14, "bold"),
            bg="light green", width=20
        ).grid(row=4, column=0, columnspan=2, pady=20)

        tk.Button(
            left, text="Delete Product",
            command=self.deleteProduct,
            font=("Arial", 14, "bold"),
            bg="salmon", width=20
        ).grid(row=5, column=0, columnspan=2, pady=10)

        # Right Side
        right = tk.Frame(self.productFrame, bg="#e6f2ff")
        right.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        tk.Label(
            right, text="Product Details",
            bg="#e6f2ff", font=("Arial", 20, "bold")
        ).pack(pady=10)

        searchFrame = tk.Frame(right, bg="#e6f2ff")
        searchFrame.pack(fill="x", pady=10)

        self.searchValue = tk.Entry(
            searchFrame, font=("Arial", 13), width=25
        )
        self.searchValue.pack(side="left", padx=10)

        tk.Button(
            searchFrame, text="Search",
            command=self.searchProduct,
            font=("Arial", 12, "bold")
        ).pack(side="left", padx=5)

        tk.Button(
            searchFrame, text="Show All",
            command=self.showProducts,
            font=("Arial", 12, "bold")
        ).pack(side="left", padx=5)

        columns = ("id", "name", "category", "price", "stock")

        self.productTable = ttk.Treeview(
            right, columns=columns, show="headings"
        )

        headings = {
            "id": "Product ID",
            "name": "Product Name",
            "category": "Category",
            "price": "Price",
            "stock": "Stock"
        }

        for col, heading in headings.items():
            self.productTable.heading(col, text=heading)
            self.productTable.column(col, width=120, anchor="center")

        self.productTable.pack(fill="both", expand=True)

    # Add Product
    def addProduct(self):
        name = self.pname.get().strip()
        category = self.pcategory.get().strip()
        price = self.pprice.get().strip()
        stock = self.pstock.get().strip()

        if not all([name, category, price, stock]):
            messagebox.showerror("Error", "Please Fill All Fields!")
            return

        try:
            price = float(price)
            stock = int(stock)

            if price <= 0 or stock < 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Error", "Enter a valid positive price and non-negative stock!"
            )
            return

        product = {
            "id": self.next_id,
            "name": name,
            "category": category,
            "price": price,
            "stock": stock
        }

        self.products.append(product)
        self.next_id += 1

        messagebox.showinfo(
            "Success", f"{name} Added Successfully!"
        )

        self.pname.delete(0, tk.END)
        self.pcategory.delete(0, tk.END)
        self.pprice.delete(0, tk.END)
        self.pstock.delete(0, tk.END)

        self.showProducts()

    # Show All Products
    def showProducts(self, data=None):
        self.productTable.delete(*self.productTable.get_children())

        if data is None:
            data = self.products

        for p in data:
            self.productTable.insert(
                "", tk.END,
                values=(
                    p["id"], p["name"], p["category"],
                    f'{p["price"]:.2f}', p["stock"]
                )
            )

    # Search Product
    def searchProduct(self):
        value = self.searchValue.get().strip().lower()

        if not value:
            messagebox.showerror("Error", "Enter Product Name or Category!")
            return

        data = [
            p for p in self.products
            if value in p["name"].lower()
            or value in p["category"].lower()
        ]

        self.showProducts(data)

        if not data:
            messagebox.showinfo("Search", "Product Not Found!")

    # Delete Product
    def deleteProduct(self):
        selected = self.productTable.selection()

        if not selected:
            messagebox.showerror("Error", "Select a Product First!")
            return

        product_id = int(
            self.productTable.item(selected[0])["values"][0]
        )

        product = next(
            (p for p in self.products if p["id"] == product_id),
            None
        )

        if product is None:
            return

        if any(item["id"] == product_id for item in self.cart):
            messagebox.showerror(
                "Error", "Remove this product from Cart First!"
            )
            return

        if messagebox.askyesno(
            "Confirm", "Do you want to delete this product?"
        ):
            self.products.remove(product)
            self.showProducts()
            messagebox.showinfo("Success", "Product Deleted Successfully!")

    # ---------------- SHOPPING CART ----------------

    def cartUI(self):
        tk.Label(
            self.cartFrame,
            text="Shopping Cart",
            bg="#e6ffe6",
            font=("Arial", 25, "bold")
        ).pack(pady=15)

        top = tk.Frame(self.cartFrame, bg="#e6ffe6")
        top.pack(pady=10)

        tk.Label(
            top, text="Product ID:",
            bg="#e6ffe6", font=("Arial", 14, "bold")
        ).pack(side="left", padx=10)

        self.cartProductID = tk.Entry(top, font=("Arial", 14), width=12)
        self.cartProductID.pack(side="left", padx=10)

        tk.Label(
            top, text="Quantity:",
            bg="#e6ffe6", font=("Arial", 14, "bold")
        ).pack(side="left", padx=10)

        self.cartQuantity = tk.Entry(top, font=("Arial", 14), width=10)
        self.cartQuantity.pack(side="left", padx=10)

        tk.Button(
            top, text="Add to Cart",
            command=self.addToCart,
            bg="light green",
            font=("Arial", 12, "bold")
        ).pack(side="left", padx=10)

        columns = ("id", "name", "price", "quantity", "total")

        self.cartTable = ttk.Treeview(
            self.cartFrame, columns=columns, show="headings"
        )

        for col, heading in zip(
            columns,
            ("Product ID", "Product Name", "Price", "Quantity", "Total")
        ):
            self.cartTable.heading(col, text=heading)
            self.cartTable.column(col, width=150, anchor="center")

        self.cartTable.pack(fill="both", expand=True, padx=30, pady=15)

        bottom = tk.Frame(self.cartFrame, bg="#e6ffe6")
        bottom.pack(pady=15)

        self.totalLabel = tk.Label(
            bottom,
            text="Total: 0.00",
            bg="#e6ffe6",
            font=("Arial", 20, "bold")
        )
        self.totalLabel.pack(side="left", padx=30)

        tk.Button(
            bottom, text="Remove Item",
            command=self.removeCartItem,
            bg="salmon",
            font=("Arial", 13, "bold")
        ).pack(side="left", padx=15)

        tk.Button(
            bottom, text="Checkout",
            command=self.checkout,
            bg="light blue",
            font=("Arial", 13, "bold")
        ).pack(side="left", padx=15)

    # Add to Cart
    def addToCart(self):
        pid = self.cartProductID.get().strip()
        qty = self.cartQuantity.get().strip()

        if not pid or not qty:
            messagebox.showerror("Error", "Enter Product ID and Quantity!")
            return

        try:
            pid = int(pid)
            qty = int(qty)

            if qty <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Error", "Enter valid Product ID and Quantity!"
            )
            return

        product = next(
            (p for p in self.products if p["id"] == pid),
            None
        )

        if product is None:
            messagebox.showerror("Error", "Product Not Found!")
            return

        cartItem = next(
            (item for item in self.cart if item["id"] == pid),
            None
        )

        currentQty = cartItem["quantity"] if cartItem else 0

        if currentQty + qty > product["stock"]:
            messagebox.showerror(
                "Error", "Not Enough Stock Available!"
            )
            return

        if cartItem:
            cartItem["quantity"] += qty
        else:
            self.cart.append({
                "id": product["id"],
                "name": product["name"],
                "price": product["price"],
                "quantity": qty
            })

        self.cartProductID.delete(0, tk.END)
        self.cartQuantity.delete(0, tk.END)

        self.showCart()

        messagebox.showinfo("Success", "Product Added to Cart!")

    # Show Cart
    def showCart(self):
        self.cartTable.delete(*self.cartTable.get_children())

        total = 0

        for item in self.cart:
            itemTotal = item["price"] * item["quantity"]
            total += itemTotal

            self.cartTable.insert(
                "", tk.END,
                values=(
                    item["id"],
                    item["name"],
                    f'{item["price"]:.2f}',
                    item["quantity"],
                    f'{itemTotal:.2f}'
                )
            )

        self.totalLabel.config(text=f"Total: {total:.2f}")

    # Remove Cart Item
    def removeCartItem(self):
        selected = self.cartTable.selection()

        if not selected:
            messagebox.showerror("Error", "Select an Item First!")
            return

        pid = int(self.cartTable.item(selected[0])["values"][0])

        self.cart = [
            item for item in self.cart
            if item["id"] != pid
        ]

        self.showCart()

    # Checkout
    def checkout(self):
        if not self.cart:
            messagebox.showerror("Error", "Your Cart is Empty!")
            return

        customer = simpledialog.askstring(
            "Customer Information",
            "Enter Customer Name:",
            parent=self.root
        )

        if customer is None:
            return

        customer = customer.strip()

        if not customer:
            messagebox.showerror("Error", "Customer Name is Required!")
            return

        # Check stock again
        for item in self.cart:
            product = next(
                (p for p in self.products if p["id"] == item["id"]),
                None
            )

            if product is None or item["quantity"] > product["stock"]:
                messagebox.showerror(
                    "Error", f"Insufficient stock for {item['name']}!"
                )
                return

        total = sum(
            item["price"] * item["quantity"]
            for item in self.cart
        )

        # Reduce Stock
        for item in self.cart:
            product = next(
                p for p in self.products
                if p["id"] == item["id"]
            )
            product["stock"] -= item["quantity"]

        order = {
            "order_id": self.next_order_id,
            "customer": customer,
            "items": [item.copy() for item in self.cart],
            "total": total
        }

        self.orders.append(order)
        self.next_order_id += 1

        messagebox.showinfo(
            "Order Successful",
            f"Order Placed Successfully!\n\n"
            f"Customer: {customer}\n"
            f"Order ID: {order['order_id']}\n"
            f"Total Amount: {total:.2f}"
        )

        self.cart.clear()

        self.showCart()
        self.showProducts()
        self.showOrders()

    # ---------------- ORDER MANAGEMENT ----------------

    def orderUI(self):
        tk.Label(
            self.orderFrame,
            text="Order History",
            bg="#fff0e6",
            font=("Arial", 25, "bold")
        ).pack(pady=20)

        columns = ("order", "customer", "items", "total")

        self.orderTable = ttk.Treeview(
            self.orderFrame,
            columns=columns,
            show="headings"
        )

        headings = {
            "order": "Order ID",
            "customer": "Customer Name",
            "items": "Total Items",
            "total": "Total Amount"
        }

        for col, heading in headings.items():
            self.orderTable.heading(col, text=heading)
            self.orderTable.column(col, width=180, anchor="center")

        self.orderTable.pack(fill="both", expand=True, padx=30, pady=20)

        tk.Button(
            self.orderFrame,
            text="Refresh Orders",
            command=self.showOrders,
            font=("Arial", 14, "bold"),
            bg="light blue"
        ).pack(pady=15)

    # Show Orders
    def showOrders(self):
        self.orderTable.delete(*self.orderTable.get_children())

        for order in self.orders:
            totalItems = sum(
                item["quantity"] for item in order["items"]
            )

            self.orderTable.insert(
                "", tk.END,
                values=(
                    order["order_id"],
                    order["customer"],
                    totalItems,
                    f'{order["total"]:.2f}'
                )
            )


root = tk.Tk()
obj = Shopping(root)
root.mainloop()
