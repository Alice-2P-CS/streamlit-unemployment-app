import streamlit as st
import pandas as pd
import altair as alt

#title 
st.markdown(
    "<h1 style='text-align: center;'>How hard is it to get your first job?</h1>",
    unsafe_allow_html=True
)

#subtitle 
st.markdown(
    "<h3 style='text-align: center;'>A European comparison</h3>",
    unsafe_allow_html=True
)

st.markdown("---")

#introductory paragraph 
st.markdown(
    """
    <div style="text-align: justify;">
    Will your university degree ensure you a smooth entry into the job market? Will you experience 
    lower unemployment rates than your compatriots of all ages thanks to this hard-earned 
    qualification? And compared to your former schoolmates who did not pursue higher education, 
    will you be at an advantage, or will you face similar unemployment rates? Across Europe, the 
    answer to these questions may strongly depend on the country you live in. Although European 
    economies are indeed highly integrated, national labour markets present very contrasting 
    situations, calling for a comparative analysis. Furthermore, your experience of entering the 
    labour market after graduation may also vary greatly depending on whether you are a man or a 
    woman. 
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")

st.markdown(
    """
    <div style="text-align: justify;">
    In what follows, the term “secondary” refers to individuals whose highest level of 
    education is secondary education, while “tertiary” refers to those who hold a 
    university degree. The terms “youth” or “recent graduates” refer to individuals who 
    obtained their highest degree within the past three years. In addition, the overall 
    unemployment rate refers to the unemployment rate measured for the general population. 
    Finally, all analyses are conducted across 30 European countries, with Europe 
    understood here in a broad sense.
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")
st.write("")
st.write("")
st.write("")

#PART ONE 

st.header("The youth disadvantage")

st.write("")

st.markdown(
    """
    <div style="text-align: justify;">
    There is nothing surprising about this statement, but recent university graduates 
    most often face particularly high unemployment rates within a given country, as if 
    there were a form of “over-unemployment” associated with being young. With the notable 
    exception of Estonia, all countries considered display higher unemployment rates among 
    recent university graduates than among the general population. 
    </div>
    """,
    unsafe_allow_html=True
)

#dataset used for the first two charts 
df12 = pd.read_csv("DV_data/cdata_overunemployment.csv")

#so that countries are displayed in descending order of overall unemployment rate
order = (
    df12[df12["segment"] == "total"]
    .sort_values("value", ascending=False)["country"]
    .tolist()
)

#to handle the exception of Estonia, where the unemployment rate among young tertiary graduates is 
#lower than the overall unemployment rate 
df12 = df12[
    (df12["segment"] == "total") | 
    ((df12["segment"] == "gap") & (df12["value"] > 0))
]

#again, so that countries are displayed in descending order of overall unemployment rate
df12["segment_order"] = df12["segment"].map({
    "total": 0,
    "gap": 1
})

#chart of the 'over-unemployment' of youth tertiary educated in 2024
chart_grad = alt.Chart(
    df12[df12["education_type"] == "tertiary"]
).mark_bar(tooltip=False).encode( #no need of tooltip for this chart 
    
    x=alt.X("country:N", sort=order, title="Country"),
    
    y=alt.Y(
        "value:Q",
        stack="zero",
        title="Unemployment rates (%)", 
        axis=alt.Axis(grid=False)
    ),
    
    #each of the three unemployment rates is assigned a colour, and we will stick to this 
    #blue = overall ; red = tertiary ; orange = secondary 
    color=alt.Color(
        "segment:N",
        scale=alt.Scale(
            domain=["total", "gap"],
            range=["#4C78A8", "#E45756"]
        ), 
        legend=alt.Legend(
            orient="top",                
            direction="horizontal",     
            title="",
            labelLimit=0,   
            labelExpr="datum.label == 'total' ? 'Overall unemployment' : 'Additional unemployment for youth tertiary educated'"
        )
    ),
    
    order=alt.Order("segment_order:Q")
)

st.write("")
st.write("")

#title of the first chart 
st.markdown(
    "<h5 style='text-align: center;'> 'Over-unemployment' among youth tertiary educated in 2024 </h5>",
    unsafe_allow_html=True
)

st.altair_chart(chart_grad, width=700, height=500)

#a comment 
st.markdown(
    """
    <div style="text-align: justify;">
    This “over-unemployment” is even more striking among young people with only a 
    secondary school qualification, as their unemployment rate is at least twice as high 
    as that observed for the overall population within a given country.
    </div>
    """,
    unsafe_allow_html=True
)

#chart of the 'over-unemployment' of youth secondary educated in 2024
chart_nongrad = alt.Chart(
    df12[df12["education_type"] == "secondary"]
).mark_bar(tooltip=False).encode( #no need of tooltip for this chart 
    
    x=alt.X("country:N", sort=order, title = "Country"),
    
    y=alt.Y(
        "value:Q",
        stack="zero",
        title="Unemployment rates (%)", 
        axis=alt.Axis(grid=False)
    ),
    
    color=alt.Color(
        "segment:N",
        scale=alt.Scale(
            domain=["total", "gap"],
            range=["#4C78A8", "#F58518"]
        ),
        legend=alt.Legend(
            orient="top",                 
            direction="horizontal",      
            title="",
            labelLimit=0, 
            labelExpr="datum.label == 'total' ? 'Overall unemployment' : 'Additional unemployment for youth secondary educated'"
        )
    ),
    
    order=alt.Order("segment_order:Q")
)

st.write("")
st.write("")

#title of the second chart 
st.markdown(
    "<h5 style='text-align: center;'> 'Over-unemployment' among youth secondary educated in 2024 </h5>",
    unsafe_allow_html=True
)

st.altair_chart(chart_nongrad, width=700, height=500)

#a comment 
st.markdown(
    """
    <div style="text-align: justify;">
    
    And this phenomenon does not appear to be new or temporary, but rather a recurring and 
    structural issue. 
    
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")

#title of the third chart 
st.markdown(
    "<h5 style='text-align: center;'> Unemployment rates between 2015 and 2024 </h5>",
    unsafe_allow_html=True
)

#data set used for the third chart 
df3 = pd.read_csv("DV_data/cdata_evolutions.csv")

#drop-down menu to select a country
selected_country = st.selectbox(
    "Select a country",
    label_visibility="collapsed", #no need to specify that we can select a country twice 
    options=sorted(df3["country"].unique()),
    index=None,
    placeholder="Choose a country" #it is already done there ! 
)

#the plot is only displayed if a country is selected 
if selected_country:
    
    df_filtered = df3[df3["country"] == selected_country]
    
    chart_evo = alt.Chart(df_filtered).mark_line().encode(
        x=alt.X("year:O", title="Year", axis=alt.Axis(labelAngle=0, labelAlign="center")),
        y=alt.Y("rate:Q", title="Unemployment rates (%)", axis=alt.Axis(grid=False)),
        color=alt.Color(
            "unemployment_type:N",
            scale=alt.Scale(
                domain=["secondary", "tertiary", "total"],
                range=["#F58518", "#E45756", "#4C78A8"]
            ),
            title="", 
            legend=alt.Legend(
                labelExpr="""
                    datum.label == 'secondary' ? 'Secondary' :
                    datum.label == 'tertiary' ? 'Tertiary' :
                    'Overall'
                """
            )
        ),
        tooltip=[] #no need of a tootip for this chart 
    )
    
    st.altair_chart(chart_evo, width="stretch")

else:
    st.info("You can select a country to display the evolution of its various unemployment rates.")

#a comment 
st.markdown(
    """
    <div style="text-align: justify;">
    
    Looking at the trends in the overall, tertiary and secondary unemployment 
    rates over a 10-year period, it appears that in the vast majority of the 30 countries 
    considered, the unemployment rate for youth with secondary education is consistently higher 
    than that of youth with tertiary education, which itself is consistently higher than the 
    overall unemployment rate. Furthermore, youth unemployment rates fluctuate much more than 
    those observed in the general population, particularly for young people with only secondary 
    education.
    
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")
st.write("")
st.write("")
st.write("")

#PART TWO 

st.header("How does higher education protect against unemployment?")

st.write("")

st.markdown(
    """
    <div style="text-align: justify;">
    
    While there does seem to be a form of “over-unemployment” associated with being young, it 
    appears to be much higher for those with only secondary education than for those with a 
    university degree. This raises the question of the “protection” against unemployment provided 
    by higher education among young people.
    
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")

#dataset used for the fourth chart 
df4 = pd.read_csv("DV_data/cdata_diploma_bonus.csv")

#we switch from a long format to a wide format, it is easier to manage here 
df_gap = df4.pivot(
    index="country",
    columns="education_type",
    values="unemployment_rate"
).reset_index()

#we create a new variable which is the difference between the tertiary and secondary unemployment rates 
df_gap["gap"] = df_gap["secondary"] - df_gap["tertiary"]

#so that countries are displayed in descending order of this difference 
df_gap = df_gap.sort_values("gap", ascending=False)

chart_gap = alt.Chart(df_gap).mark_bar().encode(
    x=alt.X("country:N", sort=df_gap["country"].tolist(), title="Country"),
    y=alt.Y("gap:Q", title="Differences in youth unemployment rates (pp)", axis=alt.Axis(grid=False)),
    color=alt.value("#6B7280"),
    tooltip=[] #no need of a tootip for this chart 
)

#title of the fourth chart 
st.markdown(
    "<h5 style='text-align: center;'> Difference in unemployment rates between youth secondary educated and youth tertiary educated in 2024 </h5>",
    unsafe_allow_html=True
)

st.altair_chart(chart_gap, width=700, height=450)

#a comment 
st.markdown(
    """
    <div style="text-align: justify;">
    
    Although always positive, the difference in unemployment rates between young people with only 
    secondary education and those with a university degree varies considerably across countries. 
    While it clearly highlights the existence of a “premium” associated with higher education in 
    all countries considered, it is not very informative on its own unless it is considered 
    alongside absolute unemployment rates and the country’s overall economic context, as 
    reflected here by its overall unemployment rate. 
    
    </div>
    """,
    unsafe_allow_html=True
)

#dataset used for the fifth chart 
df5 = pd.read_csv("DV_data/cdata_scatter_diploma.csv")

st.write("")

#drop-down menu to select a country
selected_country = st.selectbox(
    "Highlight a country", #no need to specify that we can select a country twice
    label_visibility="collapsed",
    options=sorted(df5["country"].unique()),
    index=None,
    placeholder="Choose a country" #it is already done here ! 
)

base = alt.Chart(df5).mark_circle(size=100).encode(
    x=alt.X("unemployment_total:Q", title="Overall unemployment rate (%)"),
    y=alt.Y("protection:Q", title="Education unemployment gap (secondary – tertiary, pp)"),
    color=alt.Color(
        "unemployment_tertiary:Q",
        scale=alt.Scale(
            scheme="reds", #the points are displayed with a red gradient 
            domain=[df5["unemployment_tertiary"].min(), df5["unemployment_tertiary"].max()]
        ),
        title="Tertiary unemployment (%)"
    ),
    tooltip=[ #for this chart a tooltip is usefull 
        alt.Tooltip("country:N", title="Country"),
        alt.Tooltip("unemployment_total:Q", title="Overall unemployment rate (%)", format=".1f"),
        alt.Tooltip("unemployment_tertiary:Q", title="Tertiary unemployment rate (%)", format=".1f"),
        alt.Tooltip("protection:Q", title="Education unemployment gap (pp)", format=".1f")
    ]   
)

#if a country is selected... 
if selected_country:
    
    highlight_data = df5[df5["country"] == selected_country]
    
    #the selected country is highlighted on the scatter plot : its dot becomes bigger 
    highlight = alt.Chart(highlight_data).mark_circle(size=200).encode(
        x="unemployment_total:Q",
        y="protection:Q",
        color=alt.Color(
            "unemployment_tertiary:Q",
            scale=alt.Scale(
                scheme="reds", 
                domain=[df5["unemployment_tertiary"].min(), df5["unemployment_tertiary"].max()]
            )
        ),
        tooltip=[ #for this chart a tooltip is usefull
            alt.Tooltip("country:N", title="Country"),
            alt.Tooltip("unemployment_total:Q", title="Overall unemployment rate (%)", format=".1f"),
            alt.Tooltip("unemployment_tertiary:Q", title="Tertiary unemployment rate (%)", format=".1f"),
            alt.Tooltip("protection:Q", title="Education unemployment gap (pp)", format=".1f")
        ]
    )
    
    #and the name of that country is displayed 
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

st.write("")

#title of the fifth chart 
st.markdown(
    "<h5 style='text-align: center;'> Youth unemployment gap by education level in different contexts in 2024 </h5>",
    unsafe_allow_html=True
)

st.altair_chart(chart, width="stretch", height=400)

#a comment 
st.markdown(
    """
    <div style="text-align: justify;">
    
    Although no clear trend emerges, the previous chart nevertheless illustrates the fact that a 
    similar difference in unemployment rates between young people with secondary and tertiary 
    education can mask very different national realities.  For instance, Greece and Poland both 
    display differences of around 20 percentage points, suggesting that having a university 
    degree strongly reduces youth unemployment compared to having only secondary education. 
    However, the situation for young university graduates appears far more favourable in Poland 
    than in Greece, where their unemployment rate is nearly 20 percentage points lower. 
    Furthermore, in the bottom left-hand corner of the chart, one can identify a group of 
    countries where the three unemployment rates under consideration are the lowest, indicating 
    that these are both the most prosperous countries and those where youth unemployment remains 
    relatively moderate, regardless of the level of education.
    
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")
st.write("")
st.write("")
st.write("")

#PART THREE

st.header("Youth (un)employment through a gender lens")

st.markdown(
    """
    <div style="text-align: justify;">
    
    Within a country, for a given level of education, the unemployment rate among young women can 
    be higher than that of young men, or lower, but in all cases it differs, which highlights the 
    relevance of adopting a gender-based perspective when analysing youth unemployment in Europe.
    
    </div>
    """,
    unsafe_allow_html=True
)

#dataset used for the sixth chart 
df6 = pd.read_csv("DV_data/cdata_gender.csv")

st.write("")

#title of the sixth chart 
st.markdown(
    "<h5 style='text-align: center;'> Gender differences in youth unemployment rates in 2024 </h5>",
    unsafe_allow_html=True
)

#drop-down menu to select a country
selected_country = st.selectbox(
    "Select a country bis", #no need to specify that we can select a country twice 
    label_visibility="collapsed",
    options=sorted(df6["country"].unique()),
    index=None,
    placeholder="Choose a country" #it is already done here ! 
)

st.write("")

#drop-down menu to select an education level (secondary or tertiary)
selected_education = st.selectbox(
    "Select education level",
    label_visibility="collapsed", #no need to specify that we can select an education level twice 
    options=sorted(df6["education_type"].unique()),
    index=None,
    placeholder="Choose an education level" #it is already done here !
)

#the plot is only displayed if a country and an education level are selected 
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
            axis=alt.Axis(grid=False)           
        ),
        
        color=alt.value(                         
            "#E45756" if selected_education == "tertiary" else "#F58518"
        ),
        
        tooltip=[] #no need of a tooltip for this chart 
        
    )
    
    st.altair_chart(chart_gender, width=250)

else:
    st.info("You can select a country and an education level to display the unemployment rates for young men and young women.")

st.write("")

#a comment 
st.markdown(
    """
    <div style="text-align: justify;">
    
    Looking at the data across different countries, no clear pattern emerges. For example, the 
    unemployment rate of young women with only a secondary school qualification is not consistently 
    lower than that of young men with only a secondary school qualification, as is the case in 
    France. It follows that the level of “protection” against youth unemployment provided by a 
    university degree can vary greatly depending on both gender and country.
    
    </div>
    """,
    unsafe_allow_html=True
)

#dataset used for the seventh chart 
df7 = pd.read_csv("DV_data/cdata_scatter_genre.csv")

st.write("")

#drop-down menu to select a country
selected_country_2 = st.selectbox(
    "Highlight a country", #no need to specify that we can select a country twice
    label_visibility="collapsed",
    options=sorted(df7["country"].unique()),
    index=None,
    placeholder="Choose a country", #it is already done here ! 
    key="scatter2_country"
)

scatter2 = alt.Chart(df7).mark_circle(size=100).encode(
    x=alt.X(
        "protection_female:Q",
        title="Education unemployment gap (women, pp)"
    ),
    
    y=alt.Y(
        "protection_gap_F_minus_H:Q",
        title="Education unemployment gap difference (women – men, pp)",
        scale=alt.Scale(domain=[-25, 25])
    ),
    
    color=alt.Color(
        "unemployment_female_secondary:Q",
        scale=alt.Scale(
            scheme="oranges", #the points are displayed with an orange gradient 
            domain=[
                df7["unemployment_female_secondary"].min(),
                df7["unemployment_female_secondary"].max()
            ]
        ),
        title=["Female secondary", "unemployment (%)"]
    ),
    
    tooltip=[ #for this chart a tooltip is usefull
        alt.Tooltip("country:N", title="Country"),
        alt.Tooltip("protection_female:Q", title="Education unemployment gap (women, pp)", format=".1f"),
        alt.Tooltip("unemployment_female_secondary:Q", title="Female secondary unemployment (%)", format=".1f"),
        alt.Tooltip("protection_gap_F_minus_H:Q", title="Education unemployment gap difference (women – men, pp)", format=".1f"),
    ]
)

#The x-axis is highlighted to emphasise the distinction between countries where a university 
#degree offers greater protection against unemployment for women and those where it offers greater 
#protection for men 
line = alt.Chart(pd.DataFrame({"y": [0]})).mark_rule().encode(
    y="y:Q"
)

#if a country is selected... 
if selected_country_2:
    
    highlight_data = df7[df7["country"] == selected_country_2]
    
    #the selected country is highlighted on the scatter plot : its dot becomes bigger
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
        ),
        tooltip=[ #for this chart a tooltip is usefull 
            alt.Tooltip("country:N", title="Country"),
            alt.Tooltip("protection_female:Q", title="Education unemployment gap (women, pp)", format=".1f"),
            alt.Tooltip("unemployment_female_secondary:Q", title="Female secondary unemployment (%)", format=".1f"),
            alt.Tooltip("protection_gap_F_minus_H:Q", title="Education unemployment gap difference (women – men, pp)", format=".1f")
        ]
    )
    
    #and the name of that country is displayed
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

#title of the seventh chart 
st.markdown(
    "<h5 style='text-align: center;'> Gender differences on the effect of education on youth unemployment in 2024 </h5>",
    unsafe_allow_html=True
)

st.altair_chart(chart2, width="stretch", height=450)

#a comment 
st.markdown(
    """
    <div style="text-align: justify;">
    
    In countries located above the horizontal axis, having recently obtained a university degree 
    offers greater protection against unemployment to women than to men, and the opposite holds 
    below the axis. This applies to the majority of the countries considered, and all countries 
    where unemployment rates for young women with only a secondary school qualification are among 
    the highest in Europe fall into this category. Conversely, the countries where having recently 
    obtained a university degree offers greater protection to men than to women are countries 
    where the gaps in unemployment rates between young women whose highest level of education is 
    secondary education and those with a university degree are generally smaller.
    
    </div>
    """,
    unsafe_allow_html=True
)


st.write("")
st.write("")
st.write("")
st.write("")

#last paragraph 
st.header("At a glance")

st.markdown(
    """
    <div style="text-align: justify;">
    
    Overall, a university degree does reduce the risk of unemployment among young people in Europe. 
    However, the magnitude of this advantage varies greatly across countries and between men and 
    women. In some contexts, even highly educated young people face relatively high unemployment, 
    highlighting the importance of broader economic conditions. Ultimately, this suggests that 
    while education matters, where you live in Europe also plays a key role in shaping your early 
    career prospects.
    
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")
st.write("")

st.write("Data source : Eurostat")