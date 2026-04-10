import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(layout="wide")

left, center, right = st.columns([1, 8, 1])

with center:

    st.title("Test Streamlit App")

    st.markdown("---")

    st.markdown("""Intro text here (you will write it later).""")


    st.header("The youth disadvantage")

    st.markdown("""Intro part 1 (placeholder).""")

    # =========================
    # DATA 1
    # =========================
    df12 = pd.read_csv("DV_data/cdata_overunemployment.csv")

    order = (
        df12[df12["segment"] == "total"]
        .sort_values("value", ascending=False)["country"]
        .tolist()
    )

    df12 = df12[
        (df12["segment"] == "total") | 
        ((df12["segment"] == "gap") & (df12["value"] > 0))
    ]

    # =========================
    # FIX STACK ORDER (IMPORTANT)
    # =========================
    df12["segment_order"] = df12["segment"].map({
        "total": 0,
        "gap": 1
    })

    # -------- TERTIARY --------
    #st.header("Tertiary Education")
    st.subheader("Tertiary education")

    chart_grad = alt.Chart(
        df12[df12["education_type"] == "tertiary"]
    ).mark_bar().encode(
        
        x=alt.X("country:N", sort=order),
        
        y=alt.Y(
            "value:Q",
            stack="zero",
            title="Unemployment rate (%)", 
            axis=alt.Axis(grid=False)
        ),
        
        color=alt.Color(
            "segment:N",
            scale=alt.Scale(
                domain=["total", "gap"],
                range=["#4C78A8", "#E45756"]
            )
        ),
        
        order=alt.Order("segment_order:Q"),
        
        tooltip=["country", "segment", "value"]
    ).properties(
        width=20,
        height=400, 
    )

    st.altair_chart(chart_grad)

    st.markdown("Comment...")

    # -------- SECONDARY --------
    st.subheader("Secondary Education")

    chart_nongrad = alt.Chart(
        df12[df12["education_type"] == "secondary"]
    ).mark_bar().encode(
        
        x=alt.X("country:N", sort=order),
        
        y=alt.Y(
            "value:Q",
            stack="zero",
            title="Unemployment rate (%)", 
            axis=alt.Axis(grid=False)
        ),
        
        color=alt.Color(
            "segment:N",
            scale=alt.Scale(
                domain=["total", "gap"],
                range=["#4C78A8", "#F58518"]
            ),
        ),
        
        order=alt.Order("segment_order:Q"),  # ✅ FIX FINAL
        
        tooltip=["country", "segment", "value"]
    ).properties(
        width=800,
        height=400
    )

    st.altair_chart(chart_nongrad)

    st.markdown("Comment...")

    # =========================
    # DATA 2 - EVOLUTION
    # =========================
    st.subheader("Evolution over time")

    df3 = pd.read_csv("DV_data/cdata_evolutions.csv")

    # Selectbox Streamlit
    selected_country = st.selectbox(
        "Select a country",
        options=sorted(df3["country"].unique()),
        index=None,
        placeholder="Choose a country"
    )

    # Affichage conditionnel
    if selected_country:
        
        df_filtered = df3[df3["country"] == selected_country]
        
        chart_evo = alt.Chart(df_filtered).mark_line().encode(
            x=alt.X("year:O", title="Year"),
            y=alt.Y("rate:Q", title="Unemployment rate (%)", axis=alt.Axis(grid=False)),
            color=alt.Color(
                "unemployment_type:N",
                scale=alt.Scale(
                    domain=["secondary", "tertiary", "total"],
                    range=["#F58518", "#E45756", "#4C78A8"]
                ),
                title="Type"
            ),
            tooltip=["year", "rate", "unemployment_type"]
        )
        
        st.altair_chart(chart_evo, width="stretch")

    else:
        st.info("Please select a country to display the evolution.")

    st.markdown("Comment...")

    st.header("Does higher education protect against unemployment?")

    st.markdown("""Intro part 2 (placeholder).""")


    # =========================
    # DATA 3 - GAP
    # =========================
    st.subheader("Gap between education levels")

    df4 = pd.read_csv("DV_data/cdata_diploma_bonus.csv")

    df_gap = df4.pivot(
        index="country",
        columns="education_type",
        values="unemployment_rate"
    ).reset_index()

    df_gap["gap"] = df_gap["secondary"] - df_gap["tertiary"]

    df_gap = df_gap.sort_values("gap", ascending=False)

    chart_gap = alt.Chart(df_gap).mark_bar().encode(
        x=alt.X("country:N", sort=df_gap["country"].tolist()),
        y=alt.Y("gap:Q", title="Unemployment gap", axis=alt.Axis(grid=False)),
        color=alt.value("#6B7280"),
        tooltip=["country", "gap"]
    )

    st.altair_chart(chart_gap, width="stretch")

    st.markdown("Comment...")

    # =========================
    # DATA 4 - SCATTER
    # =========================

    st.subheader("Protection vs unemployment")

    df5 = pd.read_csv("DV_data/cdata_scatter_diploma.csv")

    # Placeholder pour afficher le chart en haut
    #chart_placeholder = st.empty()

    # =========================
    # SELECTBOX (EN DESSOUS)
    # =========================
    selected_country = st.selectbox(
        "🌍 Highlight a country",
        options=sorted(df5["country"].unique()),
        index=None,
        placeholder="Choose a country"
    )

    # =========================
    # BASE SCATTER (IDENTIQUE À TON ORIGINAL)
    # =========================
    base = alt.Chart(df5).mark_circle(size=100).encode(
        x=alt.X("unemployment_total:Q", title="Overall unemployment (%)"),
        y=alt.Y("protection:Q", title="Protection index"),
        #color=alt.Color(
            #"unemployment_tertiary:Q",
            #scale=alt.Scale(scheme="reds"),
            #"title="Tertiary unemployment (%)"
        #),
        color=alt.Color(
            "unemployment_tertiary:Q",
            scale=alt.Scale(
                scheme="reds",
                domain=[df5["unemployment_tertiary"].min(), df5["unemployment_tertiary"].max()]
            ),
            title="Tertiary unemployment (%)"
        ),
        tooltip=["country"]
    )

    # =========================
    # HIGHLIGHT (UNE SEULE COUCHE EN PLUS)
    # =========================
    if selected_country:
        
        highlight_data = df5[df5["country"] == selected_country]
        
        highlight = alt.Chart(highlight_data).mark_circle(
            size=200   # 👈 plus gros uniquement
        ).encode(
            x="unemployment_total:Q",
            y="protection:Q",
            color=alt.Color(   # 👈 même couleur que le scatter
                "unemployment_tertiary:Q",
                scale=alt.Scale(scheme="reds")
            )
        )
        
        label = alt.Chart(highlight_data).mark_text(
            dx=12,
            dy=-12,
            fontSize=12,
            fontWeight="bold"
        ).encode(
            x="unemployment_total:Q",
            y="protection:Q",
            text="country:N"
        )
        
        chart = base + highlight + label

    else:
        chart = base

    # =========================
    # AFFICHAGE
    # =========================
    #chart_placeholder.altair_chart(chart, width="stretch")
    st.altair_chart(chart, width="stretch")

    st.markdown("Comment...")


    st.header("Youth (un)employment through a gender lens")

    st.markdown("""Intro part 3 (placeholder).""")


    # =========================
    # DATA 5 - GENDER
    # =========================
    st.subheader("Gender analysis")

    df6 = pd.read_csv("DV_data/cdata_gender.csv")

    # =========================
    # SELECT COUNTRY
    # =========================
    selected_country = st.selectbox(
        "🌍 Select a country",
        options=sorted(df6["country"].unique()),
        index=None,
        placeholder="Choose a country"
    )

    # =========================
    # SELECT EDUCATION TYPE
    # =========================
    selected_education = st.selectbox(
        "🎓 Select education level",
        options=sorted(df6["education_type"].unique()),
        index=None,
        placeholder="Choose an education level"
    )

    # =========================
    # CONDITIONAL DISPLAY
    # =========================
    if selected_country and selected_education:
        
        df_filtered = df6[
            (df6["country"] == selected_country) &
            (df6["education_type"] == selected_education)
        ]
        
        chart_gender = alt.Chart(df_filtered).mark_bar(size=60).encode(
            
            x=alt.X(
                "gender:N",
                title="Gender",
                axis=alt.Axis(labelAngle=0, labelAlign="center")
            ),
            
            y=alt.Y(
                "unemployment_rate:Q",
                title="Unemployment rate (%)", 
                axis=alt.Axis(grid=False)             # 👈 enlève les lignes
            ),
            
            color=alt.value(                          # 👈 couleur fixe dynamique
                "#E45756" if selected_education == "tertiary" else "#F58518"
            ),
            
            tooltip=["gender", "unemployment_rate"]
            
        )
        
        st.altair_chart(chart_gender, width=250)

    else:
        st.info("👆 Select a country and an education level to display the chart.")

    st.markdown("Comment...")

    # =========================
    # DATA 6 - SCATTER GENDER
    # =========================
    st.subheader("Gender protection gap")

    df7 = pd.read_csv("DV_data/cdata_scatter_genre.csv")

    # =========================
    # SELECTBOX (clé unique !)
    # =========================
    selected_country_2 = st.selectbox(
        "🌍 Highlight a country",
        options=sorted(df7["country"].unique()),
        index=None,
        placeholder="Choose a country",
        key="scatter2_country"
    )

    # =========================
    # SCATTER DE BASE
    # =========================
    scatter2 = alt.Chart(df7).mark_circle(size=100).encode(
        x=alt.X("protection_female:Q", title="Protection (female)"),
        
        y=alt.Y(
            "protection_gap_F_minus_H:Q",
            title="Gap (F - M)", 
            scale=alt.Scale(domain=[-25, 25])
        ),
        
        color=alt.Color(
            "unemployment_female_secondary:Q",
            scale=alt.Scale(
                scheme="oranges",
                domain=[
                    df7["unemployment_female_secondary"].min(),
                    df7["unemployment_female_secondary"].max()
                ]
            ),
            title="Female unemployment (secondary, %)"
        ),
        
        tooltip=["country"]
    )

    # =========================
    # LIGNE HORIZONTALE (y=0)
    # =========================
    line = alt.Chart(pd.DataFrame({"y": [0]})).mark_rule().encode(
        y="y:Q"
    )

    # =========================
    # HIGHLIGHT
    # =========================
    if selected_country_2:
        
        highlight_data = df7[df7["country"] == selected_country_2]
        
        highlight = alt.Chart(highlight_data).mark_circle(size=200).encode(
            x="protection_female:Q",
            y="protection_gap_F_minus_H:Q",
            color=alt.Color(
                "unemployment_female_secondary:Q",
                scale=alt.Scale(
                    scheme="oranges",
                    domain=[
                        df7["unemployment_female_secondary"].min(),
                        df7["unemployment_female_secondary"].max()
                    ]
                )
            )
        )
        
        label = alt.Chart(highlight_data).mark_text(
            dx=12,
            dy=-12,
            fontSize=12,
            fontWeight="bold"
        ).encode(
            x="protection_female:Q",
            y="protection_gap_F_minus_H:Q",
            text="country:N"
        )
        
        chart2 = scatter2 + line + highlight + label

    else:
        chart2 = scatter2 + line

    # =========================
    # AFFICHAGE
    # =========================
    st.altair_chart(chart2, width="stretch")

    st.markdown("Comment...")


    st.header("Conclusion")

    st.markdown("""Conclusion + data sources.""")