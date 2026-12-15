import streamlit as st
from app_model.db import connect_db
from app_model.records import load_csv, get_all_records

st.set_page_config(page_title="Data", page_icon=":bar_chart:", layout="wide")

conn = connect_db()


st.title("Data")
if not st.session_state.logged_in:
        st.warning("Please log in to see this page.")
        st.stop()
else:
    st.success(f"You are logged in!")

df = get_all_records(conn).dropna(subset=['language'])

# Side bar filters continent-----------
st.sidebar.header("Filters by language")

languages = df['language'].unique()
selected_language = st.sidebar.multiselect("Select a language", options=languages, default=languages)

filtered_df = df[df['language'].isin(selected_language)]

st.dataframe(filtered_df)

# -----summery numbers----------------------------
c1,c2,c3 = st.columns(3)
c1.metric("Total Records", len(filtered_df))
c2.metric("Total Stargazers", filtered_df['stargazers_count'].sum())
c3.metric("Total Forks", filtered_df['forks_count'].sum())

# two graphs in two columns-----------------------

left, right = st.columns(2)

with left:
    st.subheader("Stargazers by Language")
    st.bar_chart(filtered_df.groupby('language')['stargazers_count'].sum())

with right:
    st.subheader("Forks by Language")
    st.bar_chart(filtered_df.groupby('language')['forks_count'].sum())

# ----- data table in expanded view -----

with st.expander("View Data Table"):
    st.dataframe(filtered_df)
