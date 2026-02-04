import streamlit as st

st.set_page_config(page_title="An Apology", page_icon="💙")

st.title("💙 I Owe You an Apology")

st.write(
    "This app exists because sometimes words are hard to say out loud — "
    "but they still deserve to be said."
)

name = "Mommy"

reason = st.selectbox(
    "What am I apologizing for?",
    [
        "I put too much water in the soup ",
        "I should have asked before doing so ",
        "I made a mistake and im sorry",
        "Im also sorry for my inability to say sorry it's not that i dont want to i just feel too guilty to even say anything at that moment ",
        "from dera"
    ]
)

custom_reason = ""
if reason == "Something else":
    custom_reason = st.text_input("Briefly explain")

if st.button("Show Apology"):
    if name.strip() == "":
        st.warning("Please enter their name.")
    else:
        st.markdown("---")
        st.subheader(f"Dear {name},")

        apology_text = f"""Im sorry for putting too much water in the soup I should have asked before doing so,
        I made a mistake and im sorry,
        Im also sorry for my inability to say sorry it's not that i dont want to i just feel too guilty to even say anything at that moment ",
        from dera"
I want to sincerely apologize.

I recognize that {custom_reason if custom_reason else reason.lower()}, 
and I take full responsibility for that.
.
"""

        st.write(apology_text)
        st.image(
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExcG00bnljdmltcjdmMjh2bmxkNDBidzlkb2kweWJlNXh5N2dydzRkZSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/20GWyPuk6adsHlutWR/giphy.gif",
            width=250
        )

        st.markdown("— With honesty and respect 💙")
