import streamlit as st


# Define pages inline
def page1():
    st.title("Page 1")
    st.write("This is page 1")
    options = ["Option " + str(i) for i in range(1, 21)]
    st.selectbox("Page 1 selectbox", options)


def page2():
    st.title("Page 2")
    st.write("This is page 2")


def page3():
    st.title("Page 3")
    st.write("This is page 3")


# Create pages
page_1 = st.Page(page1, title="Page 1", icon="🏠")
page_2 = st.Page(page2, title="Page 2", icon="📊")
page_3 = st.Page(page3, title="Page 3", icon="⚙️")

pages = {"pages" : [page_1, page_2, page_3]}

# Create navigation with top position
pg = st.navigation(pages, position="top")

# Run the selected page
pg.run()

# Add content below to test selectbox
st.divider()
st.subheader("Compare Dropdown Styling")
st.write("👆 Click the top nav dropdown above")
st.write("👇 Click the selectbox dropdown below")

options = ["Option " + str(i) for i in range(1, 21)]
st.selectbox("Selectbox - should match top nav styling", options)

st.header("📊 Widget Dropdowns Comparison")

col1, col2 = st.columns(2)

with col1:
        st.subheader("🔴 BEFORE (Old Style)")
        st.caption("Current dropdown styling")

        st.selectbox(
            "Selectbox Example",
            ["Option 1", "Option 2", "Option 3", "Option 4", "Option 5"],
            key="old_selectbox",
            help="👈 Click to see OLD style",
        )


with col2:
        st.subheader("🟢 AFTER (New Style)")
        st.caption("After applying modern styling")


        st.selectbox(
            "Selectbox Example",
            ["Option 1", "Option 2", "Option 3", "Option 4", "Option 5"],
            key="new_selectbox",
            help="👈 After changes, should look modern",
        )


st.divider()

