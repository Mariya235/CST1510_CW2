import pandas as pd
import streamlit as st
import sqlite3
import bcrypt

st.set_page_config(initial_sidebar_state="expanded")

class Database:
    def __init__(self):
        self.conn = sqlite3.connect("app.db")
        
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT UNIQUE,
                password_hash TEXT
            )
        """)
        self.conn.commit()
    
    def register_user(self, username, password):
        password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
        try:
            self.conn.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, password_hash)
            )
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        
    def login(self, username, password):
        user = self.conn.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,)
        ).fetchone()
        if user:
            return bcrypt.checkpw(password.encode(), user[0])
        return False
        
db = Database()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if not st.session_state.logged_in:
    option = st.selectbox("Choose an option", ["Login", "Register"])
    
    with st.form("authentication"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button(option)
    
    if submitted:
        if not username or not password:
            st.warning("Please enter both username and password.")
        elif len(password.encode()) > 72:
            st.warning("password is too long, enter a password with 72 characters")
        elif option == "Register":
            if db.register_user(username, password):
                st.success("Registration successful! Please log in.")
            else:
                st.error("Username already exists. Please choose a different username.")
        else: 
            if db.login(username, password):
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Invalid username or password. Please try again.")
    st.stop()

if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()
    
table = db.conn.execute(
    "SELECT name FROM sqlite_master WHERE name = ?", ("laptops",)).fetchone()

if table is None:
    laptop_data = pd.read_csv(r"C:\Users\hp\CST1510_CW2\app_model\laptop_prices.csv")
    
    db.conn.execute("""
        CREATE TABLE IF NOT EXISTS laptops (
            id INTEGER PRIMARY KEY,
            Company TEXT,
            Product TEXT,
            TypeName TEXT,
            Inches REAL,
            RAM INTEGER,
            Memory TEXT,
            OpSys TEXT,
            Price_euros REAL
        )
    """)

    laptop_data.to_sql(
        "laptops", db.conn, if_exists = "append", index = False
    )

st.title("Website Visitors and Laptop Prices")

#Select a dataset
choice = st.sidebar.selectbox(
    "Choose a dataset",
    ["Website Visitors(CyberSecurity)", "Laptop Prices(IT)"]
)

if choice == "Website Visitors(CyberSecurity)":
    df = pd.read_csv(r"C:\Users\hp\CST1510_CW2\app_model\website_visitors.csv")
    st.header('Website Visitors analysis')
    
    #Filter by visitor type
    visitors= st.sidebar.multiselect(
        "VisitorType",
        df["VisitorType"].unique(),
        default=list(df["VisitorType"].unique())
    )

    df = df[df["VisitorType"].isin(visitors)]

    if df.empty:
        st.warning("No data available for the selected visitor type(s). Please select different visitor type(s).")
        st.stop()
    
    #Display important metrics
    col1, col2= st.columns(2)
    col1.metric("Total sessions", len(df))

    col2.metric(
        "Average bounce rate(%)",
        round(df["BounceRates"].mean() * 100, 2))
        
    #Display charts
    st.subheader("Sessions by visitor type")
    st.bar_chart(df["VisitorType"].value_counts())

    st.subheader("Average product pages visited by visitor type")
    st.bar_chart(
        df.groupby("VisitorType")["ProductRelated"].mean()
    )

else:
    df = pd.read_sql("SELECT * FROM laptops", db.conn)
    st.header('Laptop Prices analysis')
    
    #Filter by brand
    companies = st.sidebar.multiselect(
        "Laptop company",
        df["Company"].unique(),
        default=list(df["Company"].unique())
    )

    df = df[df["Company"].isin(companies)]

    if df.empty:
        st.warning("No data available for the selected company(s). Please select different company(s).")
        st.stop()

    #Display important metrics
    col1, col2 = st.columns(2)
    col1.metric("Total laptops", len(df))
    col2.metric(
        "Average price(EUR)",
        round(df["Price_euros"].mean(), 2)
    )

    #Display charts
    st.subheader("Number of Laptops by company")
    st.bar_chart(df["Company"].value_counts())

    st.subheader("Average price by laptop type (EUR)")
    st.bar_chart(
        df.groupby("TypeName")["Price_euros"].mean()
    )


#Display the selected data
st.subheader("Data Table")
st.dataframe(df)

if choice == "Laptop Prices(IT)":

    st.header("Manage Laptop Records")

    action = st.selectbox(
        "Select operation",
        ["Create", "Read", "Update", "Delete"]
    )

    if action == "Create":
        company = st.text_input("Company")
        product = st.text_input("Product")
        laptop_type = st.text_input("Laptop type")
        inches = st.number_input("Screen size", min_value=1.0)
        ram = st.number_input("RAM", min_value=1)
        memory = st.text_input("Storage")
        os_name = st.text_input("Operating system")
        price = st.number_input("Price", min_value=0.0)

        if st.button("Add Record"):
            db.conn.execute(
                """INSERT INTO laptops
                (Company, Product, TypeName, Inches, Ram,
                Memory, OpSys, Price_euros)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                (company, product, laptop_type, inches,
                ram, memory, os_name, price)
            )
            db.conn.commit()
            st.rerun()

    elif action == "Read":
        st.dataframe(
            pd.read_sql("SELECT * FROM laptops", db.conn)
        )

    elif action == "Update":
        record_id = st.number_input("Laptop ID", min_value=1)
        new_price = st.number_input("New price", min_value=0.0)

        if st.button("Update Record"):
            db.conn.execute(
                "UPDATE laptops SET Price_euros = ? WHERE id = ?",
                (new_price, record_id)
            )

            db.conn.commit()
            st.rerun()

    elif action == "Delete":
        record_id = st.number_input("Laptop ID", min_value=1)

        if st.checkbox("Confirm deletion"):
            if st.button("Delete Record"):
                db.conn.execute(
                    "DELETE FROM laptops WHERE id = ?",
                    (record_id,)
                )

                db.conn.commit()
                st.rerun()