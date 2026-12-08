import streamlit as st
from PIL import Image

st.title("Campus Lost & Found")

# Store items in session state so they stay while the app is running
if "found_items" not in st.session_state:
    st.session_state.found_items = []

tab1, tab2 = st.tabs(["Report Found Item", "Browse Found Items"])

with tab1:
    st.header("Report a Found Item")
    uploaded = st.file_uploader("Upload photo", type=["jpg", "png", "jpeg"])
    desc = st.text_input("Short description")
    contact = st.text_input("How to contact you (Discord / email / phone)")
    location = st.text_input("Where it was found (optional)")

    if st.button("Add to Found", key="add_found_button"):
        if uploaded and desc and contact:
            img = Image.open(uploaded)
            st.session_state.found_items.append({
                "img": img,
                "desc": desc,
                "contact": contact,
                "location": location
            })
            st.success("Item added!")
        else:
            st.warning("Please fill in photo, description, and contact.")

with tab2:
    st.header("Found Items")
    if not st.session_state.found_items:
        st.info("No items reported yet.")
    else:
        for i, item in enumerate(st.session_state.found_items):
            col1, col2 = st.columns([1, 2])
            with col1:
                st.image(item["img"], width=200)
            with col2:
                st.write(f"**Description:** {item['desc']}")
                st.write(f"**Contact:** {item['contact']}")
                if item["location"]:
                    st.write(f"**Location:** {item['location']}")
            st.divider()
