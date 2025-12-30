import streamlit as st
st.set_page_config(page_title = "GPA Calculator")
st.title("GPA calculator BY AZHAN ")
st.markdown("Enter total GPA to calculate semester GPA")
def gpa():
    with st.form(key="gpa"):
        ice = st.number_input("ICE GPA : ")
        dyn = st.number_input("DYN GPA : ")
        mp = st.number_input("MP1 GPA : ")
        eml = st.number_input("EML GPA : ")
        ode = st.number_input("ODE GPA : ")
        fm = st.number_input("FM1 GPA : ")
        ch = 17
        submit = st.form_submit_button("Calculate GPA")
        if submit:
            GPA = (dyn+mp+eml+ode+fm+ice)/ch
            if GPA > 3.7 and GPA <= 4.00:
                st.success(f"Your GPA is {GPA:.2f}")
                st.success("Remarks : Extra Ordinary")
            elif GPA <= 3.7 and GPA > 3.4:
                st.success(f"Your GPA is {GPA:.2f}")
                st.success("Remarks : Excellent")
            elif GPA <= 3.4 and GPA > 3.00:
                st.success(f"Your GPA is {GPA:.2f}")
                st.success("Remarks : Very good")
            elif GPA <= 3.00 and GPA > 2.7:
                st.warning(f"Your GPA is {GPA:.2f}")
                st.warning("Remarks : Good")
            elif GPA <= 2.7 and GPA > 2.4:
                st.warning(f"Your GPA is {GPA:.2f}")
                st.warning("Remarks : Above average")
            elif GPA <=2.4 and GPA > 2.00:
                st.warning(f"Your GPA is {GPA:.2f}")
                st.warning("Remarks : Average")
            elif GPA <=2.00 and GPA > 1.7:
                st.warning(f"Your GPA is {GPA:.2f}")
                st.warning("Remarks : Satisfactory")
            elif GPA <=1.7 and GPA > 1.4:
                st.error(f"Your GPA is {GPA:.2f}")
                st.error("Remarks : Adequate")
            elif GPA <=1.4 and GPA > 1.0:
                st.error(f"Your GPA is {GPA:.2f}")
                st.error("Remarks : Pass")
            elif GPA <=1.00 and GPA >= 0.0:
                st.error(f"Your GPA is {GPA:.2f}")
                st.error("Remarks : Fail")
            
gpa()            
            
            
            

            
