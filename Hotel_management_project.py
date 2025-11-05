"""
Hotel management script with both CLI and Streamlit UI.

Run the Streamlit UI with:

    streamlit run Hotel_management_project.py

Or run the original CLI with:

    python Hotel_management_project.py

If Streamlit is not installed, the file still supports the CLI.
"""

import os
try:
    import streamlit as st
except Exception:
    st = None


class hotelfarecal:

    room_no_count = 0

    def __init__(
        self,
        rt="",
        s=0,
        p=0,
        r=0,
        t=0,
        a=1800,
        name="",
        address="",
        cindate="",
        coutdate="",
        rno=0,
    ):

        print("*****WELCOME TO ABC HOTEL*****")

        self.rt = rt

        self.r = r

        self.t = t

        self.p = p

        self.s = s
        self.a = a
        self.name = name
        self.address = address
        self.cindate = cindate
        self.coutdate = coutdate
        self.rno = hotelfarecal.room_no_count + 1
        hotelfarecal.room_no_count = hotelfarecal.room_no_count + 1

    def inputdata(self):
        self.name = input("Enter your name:")
        self.address = input("Enter your address:")
        self.cindate = input("Enter your check in date:")
        self.coutdate = input("Enter your checkout date:")
        print("Your room no.:", self.rno, "\n")

    def roomrent(self):

        print("We have the following rooms for you:-")

        print("1.  type A---->rs 6000 PN\\-")

        print("2.  type B---->rs 5000 PN\\-")

        print("3.  type C---->rs 4000 PN\\-")

        print("4.  type D---->rs 3000 PN\\-")

        x = int(input("Enter Your Choice Please->"))

        n = int(input("For How Many Nights Did You Stay:"))

        if x == 1:

            print("you have opted room type A")

            self.s = 6000 * n

        elif x == 2:

            print("you have opted room type B")

            self.s = 5000 * n

        elif x == 3:

            print("you have opted room type C")

            self.s = 4000 * n

        elif x == 4:
            print("you have opted room type D")

            self.s = 3000 * n

        else:

            print("please choose a room")

        print("your room rent is =", self.s, "\n")

    def restaurentbill(self):

        print("*****RESTAURANT MENU*****")

        print(
            "1.water----->Rs20",
            "2.tea----->Rs10",
            "3.breakfast combo--->Rs90",
            "4.lunch---->Rs110",
            "5.dinner--->Rs150",
            "6.Exit",
        )

        while 1:

            c = int(input("Enter your choice:"))

            if c == 1:
                d = int(input("Enter the quantity:"))
                self.r = self.r + 20 * d

            elif c == 2:
                d = int(input("Enter the quantity:"))
                self.r = self.r + 10 * d

            elif c == 3:
                d = int(input("Enter the quantity:"))
                self.r = self.r + 90 * d

            elif c == 4:
                d = int(input("Enter the quantity:"))
                self.r = self.r + 110 * d

            elif c == 5:
                d = int(input("Enter the quantity:"))
                self.r = self.r + 150 * d

            elif c == 6:
                break
            else:
                print("Invalid option")

        print("Total food Cost=Rs", self.r, "\n")

    def laundrybill(self):
        print("******LAUNDRY MENU*******")

        print(
            "1.Shorts----->Rs3",
            "2.Trousers----->Rs4",
            "3.Shirt--->Rs5",
            "4.Jeans---->Rs6",
            "5.Girlsuit--->Rs8",
            "6.Exit",
        )

        while 1:

            e = int(input("Enter your choice:"))

            if e == 1:
                f = int(input("Enter the quantity:"))
                self.t = self.t + 3 * f

            elif e == 2:
                f = int(input("Enter the quantity:"))
                self.t = self.t + 4 * f

            elif e == 3:
                f = int(input("Enter the quantity:"))
                self.t = self.t + 5 * f

            elif e == 4:
                f = int(input("Enter the quantity:"))
                self.t = self.t + 6 * f

            elif e == 5:
                f = int(input("Enter the quantity:"))
                self.t = self.t + 8 * f
            elif e == 6:
                break
            else:

                print("Invalid option")

        print("Total Laundary Cost=Rs", self.t, "\n")

    def gamebill(self):
        print("******GAME MENU*******")

        print(
            "1.Table tennis----->Rs60",
            "2.Bowling----->Rs80",
            "3.Snooker--->Rs70",
            "4.Video games---->Rs90",
            "5.Pool--->Rs50==6",
            "6.Exit",
        )

        while 1:

            g = int(input("Enter your choice:"))

            if g == 1:
                h = int(input("No. of hours:"))
                self.p = self.p + 60 * h

            elif g == 2:
                h = int(input("No. of hours:"))
                self.p = self.p + 80 * h

            elif g == 3:
                h = int(input("No. of hours:"))
                self.p = self.p + 70 * h

            elif g == 4:
                h = int(input("No. of hours:"))
                self.p = self.p + 90 * h

            elif g == 5:
                h = int(input("No. of hours:"))
                self.p = self.p + 50 * h
            elif g == 6:
                break

            else:

                print("Invalid option")

        print("Total Game Bill=Rs", self.p, "\n")

    def display(self):
        print("******HOTEL BILL******")
        print("Customer details:")
        print("Customer name:", self.name)
        print("Customer address:", self.address)
        print("Check in date:", self.cindate)
        print("Check out date", self.coutdate)
        print("Room no.", self.rno)
        print("Your Room rent is:", self.s)
        print("Your Food bill is:", self.r)
        print("Your laundary bill is:", self.t)
        print("Your Game bill is:", self.p)

        self.rt = self.s + self.t + self.p + self.r

        print("Your sub total bill is:", self.rt)
        print("Additional Service Charges is", self.a)
        print("Your grandtotal bill is:", self.rt + self.a, "\n")

    # Helper methods for GUI / programmatic use (non-interactive)
    def set_customer_data(self, name, address, cindate, coutdate):
        self.name = name
        self.address = address
        self.cindate = cindate
        self.coutdate = coutdate

    def set_room_choice(self, x, n):
        # x: 1-4 room type, n: nights
        if x == 1:
            self.s = 6000 * n
        elif x == 2:
            self.s = 5000 * n
        elif x == 3:
            self.s = 4000 * n
        elif x == 4:
            self.s = 3000 * n
        else:
            raise ValueError("Invalid room type")

    def add_restaurant_item(self, choice, qty):
        prices = {1: 20, 2: 10, 3: 90, 4: 110, 5: 150}
        if choice in prices:
            self.r += prices[choice] * qty
        else:
            raise ValueError("Invalid restaurant choice")

    def add_laundry_item(self, choice, qty):
        prices = {1: 3, 2: 4, 3: 5, 4: 6, 5: 8}
        if choice in prices:
            self.t += prices[choice] * qty
        else:
            raise ValueError("Invalid laundry choice")

    def add_game_item(self, choice, hours):
        prices = {1: 60, 2: 80, 3: 70, 4: 90, 5: 50}
        if choice in prices:
            self.p += prices[choice] * hours
        else:
            raise ValueError("Invalid game choice")

    def get_bill_text(self):
        lines = []
        lines.append("******HOTEL BILL******")
        lines.append("Customer details:")
        lines.append(f"Customer name: {self.name}")
        lines.append(f"Customer address: {self.address}")
        lines.append(f"Check in date: {self.cindate}")
        lines.append(f"Check out date: {self.coutdate}")
        lines.append(f"Room no.: {self.rno}")
        lines.append(f"Your Room rent is: {self.s}")
        lines.append(f"Your Food bill is: {self.r}")
        lines.append(f"Your laundry bill is: {self.t}")
        lines.append(f"Your Game bill is: {self.p}")
        subtotal = self.s + self.t + self.p + self.r
        lines.append(f"Your sub total bill is: {subtotal}")
        lines.append(f"Additional Service Charges is {self.a}")
        lines.append(f"Your grandtotal bill is: {subtotal + self.a}")
        return "\n".join(lines)


def main():

    rooms = []
    a = None
    while 1:
        print("1.Enter Customer Data")

        print("2.Calculate rommrent")

        print("3.Calculate restaurant bill")

        print("4.Calculate laundry bill")

        print("5.Calculate gamebill")

        print("6.Show total cost")

        print("7.Rooms booked")

        print("8.EXIT")

        b = int(input("enter your choice:"))
        if b == 1:
            a = hotelfarecal()
            rooms.append({"room_no": a.rno})
            a.inputdata()
        if b == 2:
            try:
                a.roomrent()
            except Exception as e:
                print("please enter Customer data first")
        if b == 3:
            try:
                a.restaurentbill()
            except Exception as e:
                print("please enter Customer data first")
        if b == 4:
            try:
                a.laundrybill()
            except Exception as e:
                print("please enter Customer data first")
        if b == 5:
            try:
                a.gamebill()
            except Exception as e:
                print("please enter Customer data first")
        if b == 6:
            try:
                a.display()
            except Exception as e:
                print("please enter Customer data first")
        if b == 7:
            print(rooms) if len(rooms) > 0 else print("All rooms available")
        if b == 8:

            quit()


def streamlit_app():
    st.title("ABC Hotel — Booking & Billing")

    # Initialize session state
    if "inst" not in st.session_state:
        st.session_state.inst = None
    if "rooms" not in st.session_state:
        st.session_state.rooms = []

    st.sidebar.header("Customer info")
    name = st.sidebar.text_input("Name")
    address = st.sidebar.text_area("Address")
    cindate = st.sidebar.text_input("Check-in date")
    coutdate = st.sidebar.text_input("Check-out date")

    if st.sidebar.button("Create Customer"):
        inst = hotelfarecal()
        inst.set_customer_data(name, address, cindate, coutdate)
        st.session_state.inst = inst
        st.session_state.rooms.append({"room_no": inst.rno})
        st.sidebar.success(f"Customer created — Room no: {inst.rno}")

    st.header("Room selection")
    room_type = st.selectbox("Room type", ["A", "B", "C", "D"])
    nights = st.number_input("Nights", min_value=1, value=1)
    if st.button("Calculate Room Rent"):
        inst = st.session_state.get("inst")
        if not inst:
            st.warning("Create a customer first")
        else:
            mapping = {"A": 1, "B": 2, "C": 3, "D": 4}
            inst.set_room_choice(mapping[room_type], int(nights))
            st.success(f"Room rent calculated: Rs {inst.s}")

    st.header("Restaurant — add items")
    col1, col2, col3 = st.columns(3)
    with col1:
        r1 = st.number_input("Water (Rs20)", min_value=0, value=0)
        r2 = st.number_input("Tea (Rs10)", min_value=0, value=0)
    with col2:
        r3 = st.number_input("Breakfast (Rs90)", min_value=0, value=0)
        r4 = st.number_input("Lunch (Rs110)", min_value=0, value=0)
    with col3:
        r5 = st.number_input("Dinner (Rs150)", min_value=0, value=0)

    if st.button("Add Restaurant Items"):
        inst = st.session_state.get("inst")
        if not inst:
            st.warning("Create a customer first")
        else:
            for idx, qty in enumerate((r1, r2, r3, r4, r5), start=1):
                if qty:
                    inst.add_restaurant_item(idx, int(qty))
            st.success(f"Added restaurant items. Total food cost: Rs {inst.r}")

    st.header("Laundry — add items")
    l1 = st.number_input("Shorts (Rs3)", min_value=0, value=0, key="l1")
    l2 = st.number_input("Trousers (Rs4)", min_value=0, value=0, key="l2")
    l3 = st.number_input("Shirt (Rs5)", min_value=0, value=0, key="l3")
    l4 = st.number_input("Jeans (Rs6)", min_value=0, value=0, key="l4")
    l5 = st.number_input("Girlsuit (Rs8)", min_value=0, value=0, key="l5")
    if st.button("Add Laundry Items"):
        inst = st.session_state.get("inst")
        if not inst:
            st.warning("Create a customer first")
        else:
            for idx, qty in enumerate((l1, l2, l3, l4, l5), start=1):
                if qty:
                    inst.add_laundry_item(idx, int(qty))
            st.success(f"Added laundry items. Total laundry cost: Rs {inst.t}")

    st.header("Games — add hours")
    g1 = st.number_input("Table tennis (hrs) Rs60/hr", min_value=0, value=0, key="g1")
    g2 = st.number_input("Bowling (hrs) Rs80/hr", min_value=0, value=0, key="g2")
    g3 = st.number_input("Snooker (hrs) Rs70/hr", min_value=0, value=0, key="g3")
    g4 = st.number_input("Video games (hrs) Rs90/hr", min_value=0, value=0, key="g4")
    g5 = st.number_input("Pool (hrs) Rs50/hr", min_value=0, value=0, key="g5")
    if st.button("Add Game Hours"):
        inst = st.session_state.get("inst")
        if not inst:
            st.warning("Create a customer first")
        else:
            for idx, hrs in enumerate((g1, g2, g3, g4, g5), start=1):
                if hrs:
                    inst.add_game_item(idx, int(hrs))
            st.success(f"Added game hours. Total game cost: Rs {inst.p}")

    st.header("Bill & rooms")
    if st.button("Show Bill"):
        inst = st.session_state.get("inst")
        if not inst:
            st.warning("Create a customer first")
        else:
            st.text_area("Bill", value=inst.get_bill_text(), height=300)

    if st.button("Rooms Booked"):
        st.write(st.session_state.rooms)


if __name__ == "__main__":
    # If running under Streamlit (streamlit run ...), Streamlit sets
    # the environment variable STREAMLIT_RUN_MAIN during the main run.
    if st is not None and os.environ.get("STREAMLIT_RUN_MAIN"):
        streamlit_app()
    else:
        # Run original CLI when invoked with `python` or when Streamlit not available
        main()

