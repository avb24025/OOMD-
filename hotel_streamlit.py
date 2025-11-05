"""
Streamlit UI wrapper for the Hotel management project.

Run with:

    streamlit run hotel_streamlit.py

This file imports `hotelfarecal` from `Hotel_management_project.py` in the same folder
and provides a simple UI using `st.session_state`.

If Streamlit is not installed, the script prints a short message when executed directly
and falls back to explaining how to run the app.
"""

try:
    import streamlit as st
except Exception:
    st = None

import importlib
try:
    from Hotel_management_project import hotelfarecal
except Exception:
    # Try importing by filename (if module name differs)
    spec = importlib.util.spec_from_file_location("hotel_mod", "Hotel_management_project.py")
    hotel_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(hotel_mod)
    hotelfarecal = hotel_mod.hotelfarecal


def _show_metrics(inst):
    # Show key metrics for the current instance
    s = inst.s if inst else 0
    r = inst.r if inst else 0
    t = inst.t if inst else 0
    p = inst.p if inst else 0
    subtotal = s + r + t + p
    grand = subtotal + (inst.a if inst else 0)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Room rent", f"Rs {s}")
    col2.metric("Food", f"Rs {r}")
    col3.metric("Laundry", f"Rs {t}")
    col4.metric("Games", f"Rs {p}")

    st.write("---")
    col5, col6 = st.columns(2)
    col5.metric("Subtotal", f"Rs {subtotal}")
    col6.metric("Grand total", f"Rs {grand}")


def streamlit_app():
    if st is None:
        print("Streamlit is not installed. Install with: pip install streamlit")
        return

    st.set_page_config(page_title="ABC Hotel — Booking & Billing", layout="wide")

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
        if not name.strip():
            st.sidebar.error("Please enter a customer name")
        else:
            inst = hotelfarecal()
            inst.set_customer_data(name, address, cindate, coutdate)
            st.session_state.inst = inst
            st.session_state.rooms.append({"room_no": inst.rno})
            st.sidebar.success(f"Customer created — Room no: {inst.rno}")

    st.title("ABC Hotel — Booking & Billing")
    left, right = st.columns([2, 1])

    with left:
        st.header("Room selection")
        room_type = st.selectbox("Room type", ["A", "B", "C", "D"])  
        nights = st.number_input("Nights", min_value=1, value=1, step=1)
        if st.button("Calculate Room Rent"):
            inst = st.session_state.get("inst")
            if not inst:
                st.warning("Create a customer first")
            else:
                mapping = {"A": 1, "B": 2, "C": 3, "D": 4}
                inst.set_room_choice(mapping[room_type], int(nights))
                st.success(f"Room rent set: Rs {inst.s}")

        st.markdown("---")
        st.header("Restaurant — add items")
        col1, col2, col3 = st.columns(3)
        with col1:
            r1 = st.number_input("Water (Rs20)", min_value=0, value=0, key="r1")
            r2 = st.number_input("Tea (Rs10)", min_value=0, value=0, key="r2")
        with col2:
            r3 = st.number_input("Breakfast (Rs90)", min_value=0, value=0, key="r3")
            r4 = st.number_input("Lunch (Rs110)", min_value=0, value=0, key="r4")
        with col3:
            r5 = st.number_input("Dinner (Rs150)", min_value=0, value=0, key="r5")

        if st.button("Add Restaurant Items"):
            inst = st.session_state.get("inst")
            if not inst:
                st.warning("Create a customer first")
            else:
                for idx, qty in enumerate((r1, r2, r3, r4, r5), start=1):
                    if qty:
                        inst.add_restaurant_item(idx, int(qty))
                st.success(f"Added restaurant items. Total food cost: Rs {inst.r}")

        st.markdown("---")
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

        st.markdown("---")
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

    with right:
        st.header("Bill & rooms")
        inst = st.session_state.get("inst")
        _show_metrics(inst)  # show metrics even if zero

        if st.button("Show Bill"):
            if not inst:
                st.warning("Create a customer first")
            else:
                st.text_area("Bill", value=inst.get_bill_text(), height=300)

        if st.button("Rooms Booked"):
            st.write(st.session_state.rooms)

        if st.button("Reset Customer"):
            # clear session customer and retain app state
            st.session_state.inst = None
            st.session_state.rooms = []
            # Try to force a rerun if available; otherwise inform the user to refresh
            try:
                # experimental_rerun may not exist in some Streamlit builds
                st.experimental_rerun()
            except Exception:
                st.info("Customer reset. If input fields still show values, please refresh the page (F5).")


if __name__ == "__main__":
    if st is None:
        print("Streamlit is not installed. Install with: pip install streamlit")
        print("Then run: streamlit run hotel_streamlit.py")
    else:
        streamlit_app()
