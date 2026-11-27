
import os
import streamlit as st


ROOM_BACKGROUNDS = {
    "Reception Hall": "assets/reception_hall.jpg",
    "Security Room": "assets/security_room.jpg",
    "Radio Room": "assets/radio_room.jpg"
}


def show_background(location):

    image_path = ROOM_BACKGROUNDS.get(location)

    if image_path and os.path.exists(image_path):

        st.image(
            image_path,
            use_container_width=True
        )

    else:

        st.markdown(
            """
            <div style="
                height: 300px;
                background: linear-gradient(
                    135deg,
                    #07111f,
                    #172b42,
                    #05080d
                );
                border: 2px solid #29445f;
                border-radius: 15px;
                display: flex;
                align-items: center;
                justify-content: center;
                color: white;
                font-size: 28px;
                font-weight: bold;
            ">
                MYSTERYVERSE
            </div>
            """,
            unsafe_allow_html=True
        )

    st.caption(f"📍 Exploring: {location}")
