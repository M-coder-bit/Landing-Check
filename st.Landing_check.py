import streamlit as st 
import math



aircraft_data = {            # The nummers are not quite accurate but they are close enough for the purpose of my programm.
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
    #Kurdistan
    "Erbil International Airport":  4800,
    # Turkiey
    "Istanbul Airport": 4100,
}

st.title("Aircraft Landing Check 🛬")
st.caption("Data is approximated and may not be accurate. Please verify with official sources before making any decisions.")
st.caption("The data is approximate and may not be accurate. Please verify with official sources before making any decisions. Additionally, this tool is for educational purposes only and should not be used for actual flight planning or operations.")

st.divider()
sinking_rate = None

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

########## Calculations ##########
def calculate_landing_speed_scalar(x1, x2, t):
    distance = abs(x2 - x1)  # Calculate the distance in meters
    landing_speed = round(((distance / t) * 3.6) / 1.852, 2)  # Convert m/s to knots
    return landing_speed

def calculate_landing_speed_vector(x1, y1, x2, y2, t):
    distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)     # meters
    landing_speed = round(((distance / t) * 3.6) / 1.852, 2)  # Convert m/s to knots
    sinking_rate = (y1 - y2) / t  # sinking rate in m/s
    # sinking_rate = sinking_rate if 0 < sinking_rate <= 5 else None  # Check if sinking rate is within the acceptable range
    return landing_speed, sinking_rate
###################################

if landing_speed_known == "Yes":                                          # Landing speed is known
    with st.form("landing_speed_form"):
        st.subheader("Enter Landing Speed")
        landing_speed = st.number_input("Landing Speed (Knots)", value=None, min_value=50, step=1)
        st.caption("You entered: " + str(landing_speed) + " Knots")
        submitted = st.form_submit_button("Submit ✅")
        if submitted == True:
            if landing_speed is not None and landing_speed >= 50 and name is not None and airport is not None:
                st.success(f"You entered a landing speed of {landing_speed} Knots.")
            elif landing_speed is None and name is not None and airport is not None:
                st.caption("")
            elif landing_speed is not None and name is None and airport is None:
                st.warning("Please provide the wished aircraft and airport first and then proceed with the landing speed")
            elif landing_speed is not None and name is not None and airport is None:
                st.warning("Please provide the wished airport first and then proceed with the landing speed")
            elif landing_speed is not None and name is  None and airport is not None:
                st.warning("Please provide the wished aircraft first and then proceed with the landing speed")
            else:
                st.warning("Please enter a valid landing speed (minimum 50 Knots).")           
elif landing_speed_known == "No":
    speed_type = st.selectbox("Scalar or Vector?", ["Scalar", "Vector"])   # Landing speed is not known
    if speed_type == "Scalar":
        with st.form("landing_speed_form"):
            st.subheader("Calculate Landing Speed")
            st.write("Please enter the following information to calculate the landing speed:")
            x1 = st.number_input("Point A in m", value=None, step=1)
            x2 = st.number_input("Point B in m", value=None, step=1)
            t  = st.number_input("Time taken from Point A to Point B in seconds", value=None, min_value=0, step=1)
            submitted = st.form_submit_button("Calculate Landing Speed")
            if submitted:
                if x1 is not None and x2 is not None and t is not None and t > 0 and name is not None and airport is not None:
                    landing_speed = calculate_landing_speed_scalar(x1, x2, t)
                    st.session_state["speed"] = landing_speed                # so the program can save the value
                    st.success(f"Calculated Landing Speed: {landing_speed:.2f} Knots")
                elif x1 is not None and x2 is not None and t is not None and t > 0 and name is None and airport is None:
                    st.warning("Please provide the wished aircraft and airport first and then proceed with the landing speed")
                elif x1 is not None and x2 is not None and t is not None and t > 0 and name is not None and airport is None:
                    st.warning("Please provide the wished airport first and then proceed with the landing speed")
                elif x1 is not None and x2 is not None and t is not None and t > 0 and name is  None and airport is not None:
                    st.warning("Please provide the wished aircraft first and then proceed with the landing speed")
                else:
                    st.session_state.pop("vector_speed", None)  # so the programn can remove the entered value
                    st.session_state.pop("vector_sink", None)
                    st.warning("Please enter valid values for Point A, Point B, and Time.") 
                
            landing_speed = st.session_state.get("speed")
    elif speed_type == "Vector":
        with st.form("landing_speed_form"):
            st.subheader("Calculate Landing Speed")
            st.write("Please enter the coordinates and time:")

            x1 = st.number_input("Point A (x-coordinate) in m", value=None, step=1)
            y1 = st.number_input("Point A (y-coordinate) in m", value=None, step=1)
            x2 = st.number_input("Point B (x-coordinate) in m", value=None, step=1)
            y2 = st.number_input("Point B (y-coordinate) in m", value=None, step=1)

            t = st.number_input("Time from Point A to Point B in seconds",value=None, min_value=0, step=1)

            submitted = st.form_submit_button("Calculate Landing Speed")

        if submitted:
            if all(v is not None for v in (x1, y1, x2, y2, t)) and t > 0 and name is not None and airport is not None:  # short cut so i wouldnt have to ask one by one

                landing_speed, sinking_rate = calculate_landing_speed_vector(
                    x1, y1, x2, y2, t
                )
                st.session_state["vector_speed"] = landing_speed
                st.session_state["vector_sink"] = sinking_rate
            elif all(v is not None for v in (x1, y1, x2, y2, t)) and t > 0 and name is None and airport is None:
                st.warning("Please provide the wished aircraft and airport first and then proceed with the landing speed")
            elif all(v is not None for v in (x1, y1, x2, y2, t)) and t > 0 and name is not None and airport is None:
                st.warning("Please provide the wished airport first and then proceed with the landing speed")
            elif all(v is not None for v in (x1, y1, x2, y2, t)) and t > 0 and name is None and airport is not None:
                st.warning("Please provide the wished aircraft first and then proceed with the landing speed")
            else:
                st.session_state.pop("vector_speed", None)
                st.session_state.pop("vector_sink", None)
                st.warning("Please enter all coordinates and a time greater than zero")

        landing_speed = st.session_state.get("vector_speed")
        sinking_rate = st.session_state.get("vector_sink")

        if landing_speed is not None and sinking_rate is not None:
            st.success(f"Calculated speed: {landing_speed:.2f} knots")

            if sinking_rate > 5:
                st.caption("")
            elif sinking_rate < 0:
                st.warning(f"Climbing at {abs(sinking_rate):.2f} m/s.")
            elif sinking_rate == 0:
                st.info("Level movement (0 m/s).")
            else:
                st.success(f"Descent rate: {sinking_rate:.2f} m/s")

runway_sufficient = (
    runway_length is not None
    and min_runway is not None
    and runway_length >= min_runway
)

speed_ok = ( 
    min_speed is not None 
    and landing_speed is not None 
    and max_speed is not None 
    and min_speed < landing_speed < max_speed
)

if name is None or airport is None and runway_length is None:
    st.caption("")

elif landing_speed is None:
    st.info("Please enter or calculate the landing speed.")

else:
    runway_sufficient = runway_length >= min_runway
    speed_ok = min_speed <= landing_speed <= max_speed
    if landing_speed_known == "Yes" and runway_sufficient and speed_ok and name is not None and airport is not None:
        st.success(f"The runway length at {airport} is sufficient for the {name} and the landing speed is within the acceptable range ✅")
        st.balloons()
    elif landing_speed_known == "No" and runway_sufficient and speed_ok and speed_type == "Scalar" and name is not None and airport is not None:
        st.success(f"The runway length at {airport} is sufficient for the {name} and the landing speed is within the acceptable range ✅")
        st.balloons()
    elif landing_speed_known == "No" and runway_sufficient and speed_ok and speed_type == "Vector" and sinking_rate is not None and (0 < sinking_rate <= 5) and name is not None and airport is not None:
        st.success(f"The runway length at {airport} is sufficient for the {name} and the landing speed is within the acceptable range ✅")
        st.balloons()
    elif runway_sufficient and landing_speed is None and name is not None and airport is not None:
        st.success(f"The runway length at {airport} is sufficient for the {name}. ✅")
        st.warning("Landing speed not entered. Please enter the landing speed to check if it is within the acceptable range")
    else:
        if not runway_sufficient and name is not None and airport is not None:
            st.error(f"Warning!! The runway length at {airport} is NOT sufficient for the {name}. Minimum required: {min_runway} meters, available: {runway_length} meters. ❌")
        elif landing_speed is not None and not speed_ok and name is not None and airport is not None:
            st.error(f"The landing speed of {landing_speed} Knots is NOT within the acceptable range for the {name}. Acceptable range: {min_speed}-{max_speed} Knots. ❌")
        elif landing_speed_known == "No" and not runway_sufficient and speed_ok and speed_type == "Vector" and sinking_rate is not None and name is not None and airport is not None:
            st.error(f"Warning!! The runway length at {airport} is NOT sufficient for the {name}. Minimum required: {min_runway} meters, available: {runway_length} meters. ❌")
        elif landing_speed_known == "No" and runway_sufficient and not speed_ok and speed_type == "Vector" and sinking_rate is not None and name is not None and airport is not None:
            st.error(f"The landing speed of {landing_speed} Knots is NOT within the acceptable range for the {name}. Acceptable range: {min_speed}-{max_speed} Knots. ❌")
        elif landing_speed_known == "No" and runway_sufficient and  speed_ok and speed_type == "Vector" and sinking_rate is not None and (sinking_rate <= 0 or sinking_rate > 5) and name is not None and airport is not None:
            st.error(f"Warning!! The sinking rate of {sinking_rate} m/s is NOT within the acceptable range for the {name}. Acceptable range: more than 0, up to 5 m/s. ❌")
                 



# tiny bit of html
st.markdown(
"""
<a href="https://instagram.com/m.shekhaniii" target="_blank" style="position: fixed; bottom: 15px; left: 20px; z-index: 1000; text-decoration: none; color: gray; font-size: 18px;">
👤 Meer Shekhani
</a>
""",
unsafe_allow_html=True,
)
