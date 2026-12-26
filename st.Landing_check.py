import streamlit as st 



aircraft_data = {              # The nummers  are not quite accurate but they are close enough for the purpose of my programm.
                               # landing speed in knots, runway length in meters
    # Airbus
    "Airbus A300": {"min_runway": 1500, "min_speed": 125, "max_speed": 150},
    "Airbus A310": {"min_runway": 1500, "min_speed": 120, "max_speed": 145},
    "Airbus A318": {"min_runway": 1300, "min_speed": 120, "max_speed": 135},
    "Airbus A319": {"min_runway": 1350, "min_speed": 120, "max_speed": 135},
    "Airbus A320": {"min_runway": 1500, "min_speed": 125, "max_speed": 140},
    "Airbus A321": {"min_runway": 1600, "min_speed": 130, "max_speed": 145},
    "Airbus A330": {"min_runway": 1750, "min_speed": 130, "max_speed": 150},
    "Airbus A340": {"min_runway": 1800, "min_speed": 135, "max_speed": 155},
    "Airbus A350": {"min_runway": 1750, "min_speed": 130, "max_speed": 150},
    "Airbus A380": {"min_runway": 2100, "min_speed": 135, "max_speed": 155},

    # Boeing
    "Boeing 707": {"min_runway": 1900, "min_speed": 130, "max_speed": 150},
    "Boeing 727": {"min_runway": 1500, "min_speed": 125, "max_speed": 145},
    "Boeing 737": {"min_runway": 1500, "min_speed": 130, "max_speed": 145},
    "Boeing 747": {"min_runway": 2100, "min_speed": 140, "max_speed": 160},
    "Boeing 757": {"min_runway": 1500, "min_speed": 125, "max_speed": 145},
    "Boeing 767": {"min_runway": 1650, "min_speed": 130, "max_speed": 145},
    "Boeing 777": {"min_runway": 1800, "min_speed": 135, "max_speed": 155},
    "Boeing 787 Dreamliner": {"min_runway": 1600, "min_speed": 130, "max_speed": 150},

    # Lockheed
    "Lockheed L-1011 TriStar": {"min_runway": 1700, "min_speed": 130, "max_speed": 150},
    "Lockheed Constellation": {"min_runway": 1000, "min_speed": 85, "max_speed": 100},

    # Others
    "Embraer E170": {"min_runway": 1300, "min_speed": 120, "max_speed": 135},
    "Embraer E175": {"min_runway": 1350, "min_speed": 120, "max_speed": 135},
    "Embraer E190": {"min_runway": 1400, "min_speed": 125, "max_speed": 140},
    "Embraer E195": {"min_runway": 1450, "min_speed": 125, "max_speed": 140},
}

# Airports
airports = {
    # Germany
    "Frankfurt" : 4000,
    "Munich" : 4000,
    "Berlin Brandenburg" : 4000,
    "Hannover" : 3800,
    "Cologne" : 3815,
    "Bonn" : 3815,
    "Hamburg" : 3666,
    "Leipzig" : 3600,
    "Stuttgart" : 3345,
    "Düsseldorf" : 3000,
    "Karlsruhe/Baden-Baden" : 3000,
    "Frankfurt-Hahn" : 3048,
    "Dresden" : 2850,
    "Rostock-Laage" : 2800,
    "Nuremberg" : 2700,
    "Erfurt-Weimar" : 2600,
    "Kassel-Calden"   : 2500,
    "Weeze" : 2440,
    "Friedrichshafen" : 2356,
    "Memmingen" : 2300,
    "Sylt" : 2300,
    "Paderborn/Lippstadt" : 2180,
    "Münster/Osnabrück" : 2170,
    "Bremen" : 2034,
    "Dortmund" : 2000,
    "Saarbrücken" : 1990,

    "London Heathrow": 3902,
    "Paris Charles de Gaulle": 4200,
    "Amsterdam Schiphol ": 3800,
    "Zurich": 3700,
    "Vienna": 3600,
    "Dubai": 4447,
    "New York": 4423,
    "Denver": 4877,
    "Singapore Changi": 4000,
    "Innsbruck": 2000,
    "St. Maarten Princess Juliana": 2180,
}

st.title("Aircraft Landing Check 🛬")
st.caption("Please fill in the following")

st.divider()

with st.form("my_form"): 
    st.subheader("Aircraft")                                                              
    name = st.selectbox("Please enter the name of the aircraft 🛪:", list(aircraft_data.keys()), index=None)
    if name in aircraft_data:
        st.caption("You entered: " + name)
    elif name == None:
        st.caption("You entered: None. Please select an aircraft from the list.")
    else:
        st.caption("You entered: " + name + ". Please select an aircraft from the list.")

    st.subheader("Airport")
    airport = st.selectbox("Please enter the name of the airport:", list(airports.keys()), index=None)
    if airport in airports:
        st.caption("You entered: " + airport)
    elif airport == None:
        st.caption("You entered: None. Please select an airport from the list.")
    else:
        st.caption("You entered: " + airport + ". Please select an airport from the list.")

    submit = st.form_submit_button("Submit ✅")
    if submit is True and name is None and airport is None:
            st.warning("Please select an aircraft and an airport")
    elif submit is True and name is None:
        st.warning("Please select an aircraft from the list.")
    elif submit is True and airport is None:
        st.warning("Please select an airport from the list.")
    elif submit is True and name is not None and airport is not None:
        st.success("You entered: " + name + " and " + airport)
    st.info("First submit the plane and airport, then the landing speed.")

if name in aircraft_data and airport in airports:
    min_runway = aircraft_data[name]["min_runway"]
    min_speed = aircraft_data[name]["min_speed"]
    max_speed = aircraft_data[name]["max_speed"]
    runway_length = airports[airport]
    #if runway_length >= min_runway:
    #    st.success(f"The runway length at {airport} is sufficient for the {name}.")
    #else:
    #    st.error(f"The runway length at {airport} is NOT sufficient for the {name}. Minimum required: {min_runway} meters, available: {runway_length} meters.")
else:
    st.caption("")
    min_runway    = None
    min_speed     = None
    max_speed     = None
    runway_length = None
   
st.write("is the landing speed known?")
landing_speed_known = st.selectbox("Landing Speed", ["Yes", "No"])
if landing_speed_known == "Yes":
    with st.form("landing_speed_form"):
        st.subheader("Enter Landing Speed")
        landing_speed = st.number_input("Landing Speed (Knots)", value=None, min_value=50, step=1)
        st.caption("You entered: " + str(landing_speed) + " Knots")
        submitted = st.form_submit_button("Submit ✅")
        if submitted == True:
            if landing_speed is not None and landing_speed >= 50:
                st.success(f"You entered a landing speed of {landing_speed} Knots.")
            else:
                st.warning("Please enter a valid landing speed (minimum 50 Knots).")           
elif landing_speed_known == "No":
    with st.form("landing_speed_form"):
        st.subheader("Calculate Landing Speed")
        st.write("Please enter the following information to calculate the landing speed:")
        x1 = st.number_input("Point A (Radar) in m", value=None, step=1)
        x2 = st.number_input("Point B (Runway Threshold) in m", value=None, step=1)
        t = st.number_input("Time taken from Point A to Point B in seconds", value=None, min_value=0, step=1)
        submitted = st.form_submit_button("Calculate Landing Speed")
        if submitted:
            if x1 is not None and x2 is not None and t is not None and t > 0:
                distance = abs(x2 - x1)  # Calculate the distance in meters
                landing_speed = round(((distance / t) * 3.6) / 1.852, 2)  # Convert m/s to knots
                st.session_state["speed"] = landing_speed
                st.success(f"Calculated Landing Speed: {landing_speed:.2f} Knots")
            else:
                st.warning("Please enter valid values for Point A, Point B, and Time.")
        landing_speed = st.session_state.get("speed") 


if runway_length == None and min_runway == None and min_speed == None and max_speed == None and landing_speed == None:
    st.caption("")
elif runway_length == None and min_runway == None and min_speed == None and max_speed == None and landing_speed is not None:
    st.caption("Landing speed entered. Please select an aircraft and an airport to check the landing conditions.")
else:
    if runway_length >= min_runway and landing_speed is not None and (min_speed <= landing_speed <= max_speed):
        st.success(f"The runway length at {airport} is sufficient for the {name} and the landing speed is within the acceptable range. ✅")
        st.balloons()
    elif runway_length >= min_runway and landing_speed is None:
        st.success(f"The runway length at {airport} is sufficient for the {name}. ✅")
        st.warning("Landing speed not entered. Please enter the landing speed to check if it is within the acceptable range.")
    else:
        if runway_length < min_runway:
            st.error(f"Warning!! The runway length at {airport} is NOT sufficient for the {name}. Minimum required: {min_runway} meters, available: {runway_length} meters. ❌")
        if landing_speed is not None and not (min_speed <= landing_speed <= max_speed):
            st.error(f"The landing speed of {landing_speed} Knots is NOT within the acceptable range for the {name}. Acceptable range: {min_speed}-{max_speed} Knots. ❌")

# tiny bit of html
st.markdown(
"""
<a href="https://instagram.com/m.shekhaniii" target="_blank" style="position: fixed; bottom: 15px; left: 20px; z-index: 1000; text-decoration: none; color: gray; font-size: 18px;">
👤 Meer Shekhani
</a>
""",
unsafe_allow_html=True,
)