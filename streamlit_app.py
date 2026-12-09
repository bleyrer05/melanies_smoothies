# Import python packages
import streamlit as st
from snowflake.snowpark.functions import col

#cnx = st.connection("snowflake")
#session = cnx.session()

import requests
smoothiefroot_response = requests.get("[https://my.smoothiefroot.com/api/fruit/watermelon](https://my.smoothiefroot.com/api/fruit/watermelon)")
#st.text(smoothiefroot_response.json())
sf_df = st.dataframe(data=smoothiefroot_response.json(), use_container_width=True)
