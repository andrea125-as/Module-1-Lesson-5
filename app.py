
import streamlit as st

st.set_page_config(
    page_title="Pushbutton Buzzer System",
    page_icon="🔔",
    layout="centered"
)

st.title("🔔 Pushbutton Passive Buzzer System")
st.write("Simulate an Arduino pushbutton controlling a passive buzzer.")

st.subheader("Buzzer Control")

button_pressed = st.checkbox("Press the pushbutton")

if button_pressed:
    st.success("BUZZER ACTIVATED")
    st.write("Status: Sound ON")
    st.metric("Frequency", "500 Hz")
    st.write("The simulated buzzer is producing a 500 Hz tone.")
else:
    st.info("SYSTEM STANDBY")
    st.write("Status: Sound OFF")
    st.metric("Frequency", "0 Hz")
    st.write("The simulated buzzer is silent.")

st.divider()

st.subheader("Component Connections")

connections = {
    "Component": [
        "Buzzer positive (+)",
        "Buzzer negative (-)",
        "Pushbutton terminal 1",
        "Pushbutton opposite terminal"
    ],
    "Arduino connection": [
        "D9",
        "GND",
        "D2",
        "GND"
    ]
}

st.table(connections)

st.caption(
    "Note: This app is a visual simulation only. "
    "It does not directly control the physical Arduino."
)
