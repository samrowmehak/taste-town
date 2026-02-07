import streamlit as st
import mysql.connector as sql
from PIL import Image







db=sql.connect(
    
    host="localhost",
    user=("DB_USER"),
    password=("DB_PASSWORD"),
    database="taste_town"
    
)

cr=db.cursor()
cr.execute("use taste_town")

if "page" not in st.session_state:
    st.session_state["page"] = "home"

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if st.session_state["page"] == "home":

    import random

    emojis = ["🍔", "🍕", "🥗", "🍩", "🍗","🍳","🍸","☕", "🥑", "🍰", "🍜","🍟"]

    emoji_html = ""
    for _ in range(45):
        top = random.randint(0, 100)
        left = random.randint(0, 100)
        size = random.randint(24, 44)

        emoji_html += f"""
        <div style="
            position: fixed;
            top: {top}%;
            left: {left}%;
            font-size: {size}px;
            opacity: 0.35;
            pointer-events: none;
            z-index: 0;
        ">
            {random.choice(emojis)}
        </div>
        """

    # Emoji background 
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: #427A43;
        }}
        </style>

        {emoji_html}
        """,
        unsafe_allow_html=True
    )

    # Page content
    st.markdown("<h1 style='text-align:center; color:white;'>Welcome to Taste Town</h1>", unsafe_allow_html=True)
    st.caption("⭐ Loved by 1,000+ food lovers")


    img = Image.open("Rst image.jpg")
    st.image(img, use_container_width=True)
    
    st.markdown("<h5 style= color:black>🥗 **Healthy Options • 🚚 Fast Service • 💳 Easy Payment</h>",unsafe_allow_html=True)
    st.markdown("""
<style>
/* Center the main button */
div.stButton { 
    display: flex; 
    justify-content: center; 
}

/* Style the main button */
div.stButton > button {
    background-color: #FFEB3B;
    color: #1B5E20;
    border-radius: 999px;
    padding: 12px 28px;
    font-size: 18px;
    font-weight: 800;
    border: none;
}

/* Button hover */
div.stButton > button:hover {
    transform: scale(1.03);
}
</style>
""", unsafe_allow_html=True)

    if st.button("🍱 Wanna Grab Some Healthy Meals"):
        st.session_state["page"] = "auth"
        st.rerun()

#---page 2------

elif st.session_state["page"] == "auth":
    st.markdown("<h1 style='text-align:center; color:black;'>😋 Hungry? Let’s Fix That!</h1>", unsafe_allow_html=True)
    import random

    emojis = ["🍔", "🍕", "🥗", "🍩", "🍗","🍳","🍸","☕", "🥑", "🍰", "🍜","🍟"]

    emoji_html = ""
    for _ in range(45):
        top = random.randint(0, 100)
        left = random.randint(0, 100)
        size = random.randint(24, 44)

        emoji_html += f"""
        <div style="
            position: fixed;
            top: {top}%;
            left: {left}%;
            font-size: {size}px;
            opacity: 0.35;
            pointer-events: none;
            z-index: 0;
        ">
            {random.choice(emojis)}
        </div>
        """

    # Emoji background 
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: #427A43;
        }}
        </style>

        {emoji_html}
        """,
        unsafe_allow_html=True
    )

    #------login page--------------------
    img2=Image.open("items.jpg")
    st.image(img2,use_container_width=True)
    st.markdown( 
        """
        <style> 
        .stApp { background-color: #A3D78A; } 
        </style> 
        """, 
        unsafe_allow_html=True 
    ) 
    
    tab1, tab2 = st.tabs([" Sign In", " Sign Up"])
    with tab1:
        login_email=st.text_input("Email",key="login_email")
        login_password=st.text_input("password",type="password",key="login_password")
        if st.button("Sign In"):
            cr.execute(
            "select customer_id, name from customers where email= %s",
            (login_email,)
        )
            user=cr.fetchone()
            if user:
                st.session_state["logged_in"]=True
                st.session_state["customer_id"]=user[0]
                st.session_state["customer_name"]=user[1]
                st.session_state["page"]="menu"
                st.rerun()
            else:
                st.error("user not found. Please sign up.")
        

    with tab2:
        name=st.text_input("Name",key="signup_name")
        phone=st.text_input("Phone Number",key="signup_phone")
        email=st.text_input("New Email", key="signup_email")
        password=st.text_input("New Password", type="password",key="signup_password")
        
        if st.button("sign up"):
            if not name or not phone or not email or not password:
                st.warning("Please fill all fields")
            else:
                cr.execute(
                "insert into customers(Name,Email,Phone_number) values(%s,%s,%s)",
                (name,email,phone)
            )
                db.commit()
                st.success("Account created! Please sign in.")

            


# menu of restaurent

# # -------- MENU DATA --------
menu_data = {
    "🍃**Veg**": {
        "**Paneer Butter Masala** ": 220,
        "**Dal Makhani**": 180,
        "**Veg Biryani**": 200,
        "**Mixed Vegetable Curry**":190,
        "**Malai Kofta**": 140,
        "**Palak Paneer**": 210,
        "**Chole Masala**":180,
        "**Aloo Gobi**":150,
        "**Matar Paneer**":220,
        "**Mushroom Masala**":230,
        "**Baingan Bharta**":170,
        "**Veg Pulao**":180
    },
    "🍗**Non-Veg**": {
        "**Chicken Biryani**": 280,
        "**Butter Chicken**": 300,
        "**Egg Curry**": 160,
        "**Mutton Rogan Josh**":350,
        "**Fish Curry**":300,
        "**Chicken Tikka Masala**":320,
        "**Prawn Masala**":310,
        "**Chicken Korma**":310,
        "**Egg Biryani**":180,
        "**Chicken Fry**":280,
        "**Mutton Keema**":300,
        "**Fish Fry**":290
    },
    "🥤**Drinks**": {
        "**Cold Coffee**": 120,
        "**Lemonade**": 80,
        "**Soft Drink**": 40,
        "**Masala Chai**":50,
        "**Green Tea**":60,
        "**Coffee**":70,
        "**Mango Shake**":130,
        "**Strawberry Shake**":140,
        "**Lassi**":100,
        "**Butter Milk**":70,
        "**Mojito**":140,
        "**Iced Tea**":90
    },
    "🍰**Sweets**": {
        "**Gulab Jamun**": 90,
        "**Rasgulla**": 100,
        "**Ice Cream**": 110,
        "**Kulfi**":120,
        "**Jalebi**":80,
        "**Kaju Katli**":150,
        "**Rasmalai**":120,
        "**Soan Papdi**":100,
        "**Gajar Halwa**":140,
        "**Moong Dal Halwa**":150,
        "**Peda**":110,
        "**Laddu**":100

    }
}

# -------- CART --------
if "cart" not in st.session_state:
    st.session_state["cart"] = []


# elif st.session_state["page"] == "menu":
elif st.session_state["page"] == "menu":

    st.title("🍽️ Taste Town Menu")
    import random

    emojis = ["🍔", "🍕", "🥗", "🍩", "🍗","🍳","🍸","☕", "🥑", "🍰", "🍜","🍟"]

    emoji_html = ""
    for _ in range(45):
        top = random.randint(0, 100)
        left = random.randint(0, 100)
        size = random.randint(24, 44)

        emoji_html += f"""
        <div style="
            position: fixed;
            top: {top}%;
            left: {left}%;
            font-size: {size}px;
            opacity: 0.35;
            pointer-events: none;
            z-index: 0;
        ">
            {random.choice(emojis)}
        </div>
        """

    # Emoji background 
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: #427A43;
        }}
        </style>

        {emoji_html}
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <style>
        .stApp { background-color: #EEF4FF; }
        </style>
        """,
        unsafe_allow_html=True
    )

    st.success("User logged in successfully!")

    tabs=st.tabs(menu_data.keys())
    for tab,category in zip(tabs,menu_data.keys()):
        with tab:
            st.subheader(f"{category} items")

            

    # -------- DISHES --------
            for dish, price in menu_data[category].items():
                col1, col2, col3 = st.columns([3, 1, 1])

                col1.write(dish)
                col2.write(f"₹ {price}")

                if col3.button("Add", key=f"{category}_{dish}"):
                    st.session_state["cart"].append((dish, price))
                    st.success(f"{dish} added to cart")


    # -------- CART SECTION --------
    with st.sidebar:
        st.subheader("Taste Town")
        st.markdown(
    """
    <style>
    /* Sidebar background */
    [data-testid="stSidebar"] {
        background-color: #CFE0FF;  /* change this color */
    }

    /* Sidebar text color */
    [data-testid="stSidebar"] * {
        color: black;
    }
    </style>
    """,
    unsafe_allow_html=True
)
    


        with st.expander("🛒 Your Cart", expanded=True):
            if st.session_state["cart"]:
                total = 0
                for idx, item in enumerate(st.session_state["cart"]):
                    dish = item[0]
                    price = item[1]

                    st.write(f"{dish} - ₹ {price}")

                    if st.button(f"❌ {dish}", key=f"remove_{idx}"):
                        st.session_state["cart"].pop(idx)
                        st.rerun()

                    total += price

                st.write(f"### 💰 Total Bill: ₹ {total}")
                #--------payment---------
                st.divider()
                st.subheader("💳 Payment Method")

                payment_method = st.radio(
                "Choose payment option",
                ["UPI", "Cash", "Card"]
            )
                #---db-----
                
                if st.button("Place Order"):
                    cr.execute("""
                INSERT INTO orders (customer_id, Order_time, Payment_method, Total_amount)
                VALUES (%s, NOW(), %s, %s)
                    
                """,(st.session_state["customer_id"], payment_method, total))
                    order_id=cr.lastrowid
                    for dish,price in st.session_state["cart"]:
                        cr.execute(
                            """
                    INSERT INTO order_items (Order_id, Dish_name, Price)
                    VALUES (%s, %s, %s)
                    """,(order_id, dish, price)
                        )
                        db.commit()
                        st.success("🎉 Order placed successfully!")
                        st.balloons()
                        st.session_state["cart"] = []
                    

            else:
                st.info("Cart is empty")
                st.button("Place Order", disabled=True)

    
    # -------- LOGOUT --------
    if st.button("Logout"):
        st.session_state["logged_in"] = False
        st.session_state["page"] = "home"
        st.session_state["cart"] = []  # clear cart on logout
        st.rerun()
    





            




   
    
 










# # -------- MENU DATA --------
# menu_data = {
#     "Veg": {
#         "Paneer Butter Masala": 220,
#         "Dal Makhani": 180,
#         "Veg Biryani": 200
#     },
#     "Non-Veg": {
#         "Chicken Biryani": 280,
#         "Butter Chicken": 300,
#         "Egg Curry": 160
#     },
#     "Drinks": {
#         "Cold Coffee": 120,
#         "Lemonade": 80,
#         "Soft Drink": 60
#     },
#     "Sweets": {
#         "Gulab Jamun": 90,
#         "Rasgulla": 100,
#         "Ice Cream": 110
#     }
# }

# # -------- CART --------
# if "cart" not in st.session_state:
#     st.session_state["cart"] = []


# # elif st.session_state["page"] == "menu":
# elif st.session_state["page"] == "menu":

#     st.title("🍽️ Taste Town Menu")
#     st.markdown(
#         """
#         <style>
#         .stApp { background-color: #e8e874; }
#         </style>
#         """,
#         unsafe_allow_html=True
#     )

#     st.success("User logged in successfully!")

#     # -------- CATEGORY SELECTION --------
#     category = st.selectbox("Choose Category", menu_data.keys())

#     st.subheader(f"{category} Items")

#     # -------- SHOW DISHES --------
#     for dish, price in menu_data[category].items():
#         col1, col2, col3 = st.columns([3, 1, 1])

#         col1.write(dish)
#         col2.write(f"₹ {price}")

#         if col3.button("Add", key=f"{category}_{dish}"):
#             st.session_state["cart"].append((dish, price))
#             st.success(f"{dish} added to cart")

#     # -------- CART SECTION --------
#     st.divider()
#     st.subheader("🛒 Your Cart")

#     if st.session_state["cart"]:
#         total = 0
#         for item, price in st.session_state["cart"]:
#             st.write(f"{item} - ₹ {price}")
#             total += price

#         st.write(f"### Total Bill: ₹ {total}")
#     else:
#         st.info("Cart is empty")

#     # -------- LOGOUT --------
#     if st.button("Logout"):
#         st.session_state["logged_in"] = False
#         st.session_state["page"] = "home"
#         st.session_state["cart"] = []  # clear cart on logout
#         st.rerun()


   