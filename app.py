import streamlit as st
from predict import predict_house_price

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="HOMI",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CSS ----------------

st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">

<style>

html, body, [class*="css"]{
    font-family: 'Poppins', sans-serif;
}

/* ---------- Background ---------- */

.stApp{
background:linear-gradient(
180deg,
#EAF7FF 0%,
#F8FCFF 45%,
#EEFDF5 100%);
}

/* Hide Streamlit branding */

#MainMenu,
header,
footer{
visibility:hidden;
}

/* ---------- Hero ---------- */

.hero{

padding:40px;

border-radius:28px;

background:rgba(255,255,255,.72);

backdrop-filter:blur(16px);

border:1px solid #D9ECF7;

box-shadow:0 15px 45px rgba(91,170,255,.18);

text-align:center;

margin-bottom:35px;

}

.hero h1{

font-size:58px;

font-weight:800;

color:#2363A5;

margin-bottom:8px;

}

.hero p{

font-size:20px;

font-weight:500;

color:#60788C;

}

/* ---------- Cards ---------- */

.card{

background:white;

border-radius:24px;

padding:28px;

border:2px solid #DDEFF9;

box-shadow:0 12px 30px rgba(0,0,0,.06);

margin-bottom:25px;

}

.card-title{

font-size:28px;

font-weight:700;

color:#2C628C;

margin-bottom:20px;

}

/* ---------- Labels ---------- */

label{

font-size:15px !important;

font-weight:600 !important;

color:#355C7D !important;

}

/* ---------- Text Inputs ---------- */

.stTextInput input{

background:white !important;

color:#264653 !important;

border-radius:14px !important;

border:2px solid #D8EAF8 !important;

padding:10px;

}

/* ---------- Number Inputs ---------- */

.stNumberInput input{

background:white !important;

color:#264653 !important;

border-radius:14px !important;

border:2px solid #D8EAF8 !important;

text-align:center;

font-weight:600;

}

/* ---------- BEAUTIFUL SELECT BOX ---------- */

div[data-baseweb="select"] > div{

background:linear-gradient(135deg,#FFFFFF,#F4FCFF) !important;

border:2px solid #BFE6F7 !important;

border-radius:16px !important;

min-height:58px !important;

box-shadow:0 4px 12px rgba(0,0,0,.06);

transition:all .3s ease;

}

div[data-baseweb="select"] > div:hover{

border-color:#69C6FF !important;

box-shadow:0 8px 20px rgba(105,198,255,.25);

}

div[data-baseweb="select"] span{

color:#2B5F8C !important;

font-size:16px !important;

font-weight:600 !important;

}

div[data-baseweb="select"] svg{

fill:#45A5D9 !important;

}

div[data-baseweb="select"]:focus-within > div{

border:2px solid #57B8FF !important;

box-shadow:0 0 0 4px rgba(87,184,255,.18);

}

/* ---------- Buttons ---------- */

.stButton>button{

width:100%;

height:65px;

font-size:22px;

font-weight:700;

border:none;

border-radius:18px;

color:white;

background:linear-gradient(90deg,#57B8FF,#64D8AE);

transition:.35s;

box-shadow:0 12px 30px rgba(87,184,255,.30);

}

.stButton>button:hover{

transform:translateY(-3px);

box-shadow:0 18px 40px rgba(87,184,255,.45);

}

/* ---------- Success Message ---------- */

.stSuccess{

border-radius:20px !important;

}

</style>

""", unsafe_allow_html=True)

# ---------------- HERO ----------------

st.markdown("""

<div class="hero">

<h1>🏡 HOMI</h1>

<p>
Find Your Home's Worth in Seconds with Artificial Intelligence
</p>

</div>

""", unsafe_allow_html=True)

# ---------------- LAYOUT ----------------

left, right = st.columns(2)

with left:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown(
        '<div class="card-title">🏠 Property Details</div>',
        unsafe_allow_html=True
    )

    property_type = st.selectbox(
        "Property Type",
        [
            "House",
            "Flat",
            "Upper Portion",
            "Lower Portion",
            "Farm House",
            "Room",
            "Penthouse"
        ]
    )


    city = st.selectbox(
        "City",
        [
            "Karachi",
            "Lahore",
            "Islamabad",
            "Rawalpindi",
            "Faisalabad"
        ]
    )


    location = st.selectbox(
        "📍 Location",
        [
            "DHA Defence",
            "Bahria Town Karachi",
            "Bahria Town",
            "Gulistan-e-Jauhar",
            "Bahria Town Rawalpindi",
            "Gulshan-e-Iqbal Town",
            "North Nazimabad",
            "North Karachi",
            "Gadap Town",
            "Scheme 33",
            "Johar Town",
            "Federal B Area",
            "Cantt",
            "Clifton",
            "F-8",
            "F-7",
            "F-10",
            "Nazimabad",
            "Jamshed Town",
            "E-11"
        ]
    )

    bedrooms = st.number_input(
        "Bedrooms",
        min_value=1,
        value=3
    )

    baths = st.number_input(
        "Bathrooms",
        min_value=1,
        value=3
    )



with right:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown(
        '<div class="card-title">📐 Property Measurements</div>',
        unsafe_allow_html=True
    )

    latitude = st.number_input(
        "Latitude",
        value=24.8607
    )

    longitude = st.number_input(
        "Longitude",
        value=67.0011
    )


    # -------- AREA INPUTS --------

    area_type = st.selectbox(
        "📏 Area Unit",
        [
            "Marla",
            "Kanal"
        ]
    )


    area_size = st.number_input(
        "📐 Area Size",
        min_value=1.0,
        value=10.0
    )


    # -------- CONVERT AREA --------

    if area_type == "Kanal":
        area_marla = area_size * 20
    else:
        area_marla = area_size


    # Show converted value on right side
    st.info(f"Converted Area: {area_marla:.0f} Marla")


    # -------- AUTOMATIC AREA CATEGORY --------

    if area_type == "Kanal":

        if area_size <= 5:
            area_category = "1-5 Kanal"

        elif area_size <= 10:
            area_category = "5-10 Kanal"

        elif area_size <= 15:
            area_category = "10-15 Kanal"

        else:
            area_category = "15-20 Kanal"


    else:

        if area_size <= 5:
            area_category = "0-5 Marla"

        elif area_size <= 10:
            area_category = "5-10 Marla"

        elif area_size <= 15:
            area_category = "10-15 Marla"

        else:
            area_category = "15-20 Marla"


    st.markdown("</div>", unsafe_allow_html=True)


 
    # -------- CONVERT TO MODEL FORMAT --------

    # Model was trained on Marla
    if area_type == "Kanal":
        area_marla = area_size * 20
    else:
        area_marla = area_size



    # -------- AUTOMATIC AREA CATEGORY --------

    if area_type == "Kanal":

        if area_size <= 5:
            area_category = "1-5 Kanal"

        elif area_size <= 10:
            area_category = "5-10 Kanal"

        elif area_size <= 15:
            area_category = "10-15 Kanal"

        else:
            area_category = "15-20 Kanal"


    else:

        if area_size <= 5:
            area_category = "0-5 Marla"

        elif area_size <= 10:
            area_category = "5-10 Marla"

        elif area_size <= 15:
            area_category = "10-15 Marla"

        else:
            area_category = "15-20 Marla"



    st.markdown("</div>", unsafe_allow_html=True)



# ---------------- PREDICTION ----------------

st.write("")

if st.button("✨ Predict Property Value"):

    house_data = {
        "latitude": latitude,
        "longitude": longitude,
        "bedrooms": bedrooms,
        "baths": baths,
        "Area_Marla": area_marla,
        "property_type": property_type,
        "location": location,
        "city": city,
        "Area Type": area_type,
        "Area Category": area_category
    }

    prediction = predict_house_price(house_data)

    if prediction >= 10000000:
        display_price = f"PKR {prediction/10000000:.2f} Crore"
    elif prediction >= 100000:
        display_price = f"PKR {prediction/100000:.2f} Lakh"
    else:
        display_price = f"PKR {prediction:,.0f}"

    st.markdown(
        f"""
        <div style="
            background:#EAF8FF;
            padding:30px;
            border-radius:20px;
        ">
        <h2 style="text-align:center;color:#2B5F8C;">
            ✨ Estimated Property Value
        </h2>

        <h1 style="text-align:center;color:#1F8A5B;">
            {display_price}
        </h1>

        <p style="text-align:center;color:#5E7387;">
            AI Generated Estimate
        </p>

        </div>
        """,
        unsafe_allow_html=True,
    )


# ⬇️ IMPORTANT: NO INDENTATION HERE
# Footer starts after the button block ends

st.markdown(
    """
    <div style="
        margin-top:80px;
        padding:35px 20px;
        text-align:center;
        background:white;
        border-top:1px solid #DDEFF9;
        border-radius:24px 24px 0 0;
        color:#60788C;
        font-family:Poppins, sans-serif;
    ">

    <h3 style="
        color:#2363A5;
        font-size:24px;
        margin-bottom:10px;
    ">
        🏡 HOMI
    </h3>

    <p style="font-size:14px;margin:8px;">
        AI-powered house price estimation platform
    </p>

    <p style="font-size:14px;margin:8px;">
        📧 homi.project@gmail.com &nbsp; | &nbsp;
        💬 Feedback & Suggestions
    </p>

    <p style="font-size:14px;margin:8px;">
        For queries, feedback, and technical support, contact our team.
    </p>

    <hr style="
        width:70%;
        border:0;
        border-top:1px solid #DDEFF9;
        margin:20px auto;
    ">

    <p style="
        font-size:13px;
        color:#7A8FA3;
        margin:0;
    ">
        © 2026 HOMI Technologies. All rights reserved.
    </p>

    <p style="
        font-size:12px;
        color:#9AA9B8;
        margin-top:8px;
    ">
        This platform uses Artificial Intelligence models to provide
        estimated property valuations.
    </p>

    </div>
    """,
    unsafe_allow_html=True
)