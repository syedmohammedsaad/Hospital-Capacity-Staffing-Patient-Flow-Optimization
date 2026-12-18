import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Hospital Capacity & Patient Flow", page_icon="🏥", layout="wide")
st.title("🏥 Hospital Capacity, Staffing & Patient Flow")
st.caption("Bed utilisation, throughput, emergency wait indicators and staffing coverage · Synthetic sample")
df=pd.read_csv("data/daily_operations.csv")
df["date"]=pd.to_datetime(df["date"],errors="coerce")
for c in ["beds_available","occupied_beds","admissions","discharges","avg_ed_wait_minutes","nursing_staff_on_duty"]:
    df[c]=pd.to_numeric(df[c],errors="coerce").fillna(0)
df["occupancy_pct"]=(df.occupied_beds/df.beds_available.replace(0,pd.NA)*100).fillna(0)
df["net_flow"]=df.admissions-df.discharges
df["staff_per_5_beds"]=df.nursing_staff_on_duty/(df.occupied_beds/5).replace(0,pd.NA)
st.sidebar.header("Filter operations")
units=st.sidebar.multiselect("Unit",sorted(df.unit.unique()),default=sorted(df.unit.unique()))
dates=st.sidebar.date_input("Date range",(df.date.min().date(),df.date.max().date()))
d=df[df.unit.isin(units)]
if isinstance(dates,tuple) and len(dates)==2:
    d=d[(d.date.dt.date>=dates[0])&(d.date.dt.date<=dates[1])]
a,b,c,e=st.columns(4)
a.metric("Average occupancy",f"{d.occupancy_pct.mean():.1f}%")
b.metric("Occupied beds",f"{d.occupied_beds.sum():,.0f}")
c.metric("Admissions",f"{d.admissions.sum():,.0f}")
e.metric("Average ED wait",f"{d.avg_ed_wait_minutes.mean():.1f} min")
left,right=st.columns(2)
with left:
    daily=d.groupby(["date","unit"],as_index=False).occupancy_pct.mean()
    st.subheader("Occupancy trend")
    st.plotly_chart(px.line(daily,x="date",y="occupancy_pct",color="unit",markers=True,labels={"occupancy_pct":"Occupancy (%)","date":"Date"}),use_container_width=True)
with right:
    waits=d.groupby("unit",as_index=False).avg_ed_wait_minutes.mean()
    st.subheader("Average ED wait by unit")
    st.plotly_chart(px.bar(waits,x="unit",y="avg_ed_wait_minutes",color="unit",labels={"avg_ed_wait_minutes":"Minutes","unit":"Unit"}),use_container_width=True)
st.subheader("Operational snapshots")
st.dataframe(d.assign(high_occupancy=d.occupancy_pct>=90)[["date","unit","beds_available","occupied_beds","occupancy_pct","admissions","discharges","net_flow","avg_ed_wait_minutes","nursing_staff_on_duty","staff_per_5_beds","high_occupancy"]],use_container_width=True,hide_index=True)
st.download_button("Download filtered operations CSV",d.to_csv(index=False).encode(),"filtered_operations.csv","text/csv")
st.info("All data is synthetic. The staff-per-five-occupied-beds measure is an illustrative proxy, not a clinical staffing standard or patient-care recommendation.")
