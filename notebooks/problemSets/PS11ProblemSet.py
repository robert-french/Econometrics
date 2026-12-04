# /// script
# requires-python = ">=3.14,<3.15"
# dependencies = [
#     "marimo>=0.23.3,<0.25",
# ]
# ///

import marimo

__generated_with = "0.24.0"
__preliminary__ = False
__description__ = "Problem Set 11 with worked solutions beneath each question."
app = marimo.App(
    app_title="Problem Set 11: Panel Data",
    css_file="../marimo-overrides.css",
)


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    def qa(question, solution, indent=False):
        # Native <details> instead of mo.accordion: the shared name attribute
        # makes the browser close every other solution when one is opened.
        # Styling (bold header, chevron, blue body) lives in marimo-overrides.css
        # under details.ps-solution.
        panel = mo.Html(
            '<details class="ps-solution" name="ps-solution">'
            "<summary>Solution</summary>"
            f'<div class="ps-solution-body">{mo.md(solution).text}</div>'
            "</details>"
        )
        block = mo.vstack([mo.md(question), panel], gap=0.5)
        if indent:
            return block.style({"margin-left": "1.75em"})
        return block

    return (qa,)


@app.cell(hide_code=True)
def _(mo):
    mo.sidebar(
        [
            mo.md(
                '<div>'
                '<a href="https://robert-french.github.io/Econometrics/" target="_self" style="display: flex; align-items: center; gap: 0.5em; margin: 0;">'
                '<img src="https://robert-french.github.io/Econometrics/LMU_SquareOrig.png" alt="" style="height: 1.6em; width: auto; display: block;">'
                '<span>ECON 3300 Course home</span>'
                '</a>'
                '<h1 style="margin: 0.25em 0 0;"><a href="#top">Problem Set 11</a></h1>'
                '</div>'
            ),
            mo.md(
                r"""
                **Panel Data**

                - [Problem 0. Prepare before attempting the problems](#prob0)
                - [Problem 1. Panel data and the difference regression](#prob1)
                - [Problem 2. Fixed effects regression](#prob2)
                - [Problem 3. Using entity fixed effects](#prob3)
                - [Problem 4. Time fixed effects and two-way fixed effects](#prob4)
                - [Problem 5. Reading a panel regression table](#prob5)
                - [Problem 6. Using two-way fixed effects](#prob6)
                - [Problem 7. Prepare for the Tuesday quiz](#prob7)
                """
            ),
        ],
        width="300px",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md('<a href="https://robert-french.github.io/Econometrics/" target="_self">← Course home</a>')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="top"></a>
    # Problem Set 11: Panel Data

    Due at the beginning of class on Tuesday, December 1.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="prob0"></a>
    ## Problem 0. Prepare before attempting the problems

    Before attempting the problems below, spend around 3 hours reviewing the Lecture 15 and Lecture 16 notebooks on the course website, together with your class notes. Work through the interactive figures as you read, and keep a list of anything you find difficult. Discuss the items on that list with your classmates, bring them to the peer mentors, or come to office hours. The problems below will go much more smoothly after this review.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="prob1"></a>
    ## Problem 1. Panel data and the difference regression

    A researcher wants to know whether job training raises wages. She observes the same four workers in 2023 and in 2025 and records each worker's hours of job training during the year and hourly wage in dollars.

    | Worker | Training hours, 2023 | Wage, 2023 | Training hours, 2025 | Wage, 2025 |
    |:---|:---:|:---:|:---:|:---:|
    | A | 10 | 30 | 20 | 33 |
    | B | 20 | 26 | 20 | 27 |
    | C | 30 | 22 | 50 | 27 |
    | D | 40 | 18 | 50 | 21 |
    """)
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **1.** Using the notation of Section 15.2 of the Lecture 15 notebook, what are $n$ and $T$ in this dataset? How many observations are in the dataset? Is the panel balanced?
        """,
        r"""
        $n = 4$ and $T = 2$, so there are $4 \times 2 = 8$ observations. The panel is balanced, since every worker is observed in both years.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **2.** For each worker, compute the change in training hours and the change in the wage between 2023 and 2025. Then use the formulas for $\hat{\beta}_1$ and $\hat{\beta}_0$ from Lecture 5 to estimate the difference regression of the change in the wage on the change in training hours.
        """,
        r"""
        | Worker | Change in training hours | Change in wage |
        |:---|:---:|:---:|
        | A | $10$ | $3$ |
        | B | $0$ | $1$ |
        | C | $20$ | $5$ |
        | D | $10$ | $3$ |

        The average changes are $10$ hours and &#36;3, so

        $$
        \hat{\beta}_1 = \frac{(-10)(-2) + (10)(2)}{(-10)^2 + 10^2} = \frac{40}{200} = 0.20,
        \qquad
        \hat{\beta}_0 = 3 - 0.20 \times 10 = 1.
        $$
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **3.** Interpret your estimates of the slope ($\hat{\beta}_1$) and the intercept ($\hat{\beta}_0$) from the difference regression in words.
        """,
        r"""
        $\hat{\beta}_1 = 0.20$: a worker whose training rose by one more hour saw their hourly wage rise by 20 cents more, on average. $\hat{\beta}_0 = 1$: the wage of a worker whose training did not change rose by &#36;1, on average.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **4.** A regression of the wage on training hours using only the 2023 data gives a slope of $-0.40$. Name one worker characteristic that does not change over time and could explain why the 2023 slope is negative while the difference regression slope is positive.
        """,
        r"""
        Ability. More able workers earn higher wages and may take less training. Ability does not change over time, so it subtracts out of the difference regression.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **5.** Give one example of an omitted factor that could still bias the slope estimate from the difference regression.
        """,
        r"""
        A promotion between 2023 and 2025, which brings both more training and a higher wage. It changes over time, so it does not subtract out.
        """,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="prob2"></a>
    ## Problem 2. Fixed effects regression

    Section 15.4 of the Lecture 15 notebook plots six of the 150 farms and lets you choose between "One pooled line" and "One intercept per farm (fixed effects)".
    """)
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **1.** Select "One pooled line" and record the slope from the caption. Then select "One intercept per farm (fixed effects)" and record the common slope.
        """,
        r"""
        $-0.25$ and $+0.31$.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **2.** In the chart, find the points for Farm 8 and the points for Farm 111. Farm 8 applies more nitrogen than Farm 111 but has lower yields. Use these two farms to explain how the pooled line can slope downward even though yields rise with nitrogen within each farm.
        """,
        r"""
        Farm 8's points sit to the lower right of Farm 111's points, so one line through both farms slopes downward. The gap between the two farms reflects soil quality, not nitrogen.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **3.** Over the six seasons, Farm 8 averaged 199 pounds of nitrogen and a yield of 142 bushels per acre, and Farm 111 averaged 149 pounds and 214 bushels. In the fixed effects regression, each farm's fitted regression line passes through that farm's average nitrogen and average yield. Use the formula for $\hat{\beta}_0$ from Lecture 5, together with the common slope you recorded, to compute the intercept ($\hat{\beta}_0$) of each of these two farms' fitted regression lines.
        """,
        r"""
        Farm 8: $142 - 0.31 \times 199 \approx 80.3$. Farm 111: $214 - 0.31 \times 149 \approx 167.8$.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **4.** What does the difference between the two intercepts represent?
        """,
        r"""
        How much more Farm 111 produces than Farm 8 at the same level of nitrogen, about $87.5$ bushels per acre, because of characteristics that do not change over time, such as soil quality.
        """,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="prob3"></a>
    ## Problem 3. Using entity fixed effects

    A researcher studies a panel of 200 manufacturing firms observed every year from 2010 to 2019. For each firm $i$ and year $t$, she observes output per worker in thousands of dollars, $\text{Prod}_{it}$, annual training hours per worker, $\text{Train}_{it}$, and the number of workers, $\text{Size}_{it}$. She estimates

    $$
    \text{Prod}_{it} = \beta_0 + \beta_1 \text{Train}_{it} + \beta_2 \ln(\text{Size}_{it}) + \alpha_i + \varepsilon_{it}
    $$

    with and without the firm fixed effects $\alpha_i$. Standard errors are in parentheses.

    | | (1) | (2) |
    |:---|:---:|:---:|
    | $\text{Train}_{it}$ | $1.50$ | $0.60$ |
    | | $(0.30)$ | $(0.20)$ |
    | $\ln(\text{Size}_{it})$ | $2.00$ | $0.50$ |
    | | $(0.80)$ | $(0.60)$ |
    | Firm fixed effects | No | Yes |
    | Observations | 2,000 | 2,000 |
    | $R^2$ | $0.12$ | $0.58$ |
    """)
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **1.** Section 15.4 of the Lecture 15 notebook writes the farm fixed effect as $\alpha_i = \gamma_1 \text{F1}_i + \gamma_2 \text{F2}_i + \cdots + \gamma_{149} \text{F149}_i$, where $\text{F1}_i$ through $\text{F149}_i$ are binary indicator variables for 149 of the 150 farms. Write the firm fixed effect $\alpha_i$ in column (2) in the same way. Then state when the first indicator variable in your expression equals 1 and when it equals 0.
        """,
        r"""
        $\alpha_i = \gamma_1 \text{F1}_i + \gamma_2 \text{F2}_i + \cdots + \gamma_{199} \text{F199}_i$. The indicator $\text{F1}_i$ equals 1 when firm $i$ is Firm 1 and 0 otherwise.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **2.** The firm fixed effects hold constant every firm characteristic that affects productivity and did not change between 2010 and 2019, whether or not the researcher observes it. Give two examples of such characteristics.
        """,
        r"""
        The firm's industry and its location.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **3.** Compute two separate predictions. First, use column (1) to compute the predicted change in output per worker when training rises by 5 hours per worker, holding firm size constant. Second, compute the same predicted change using column (2).
        """,
        r"""
        Column (1): $1.50 \times 5 = 7.5$ thousand dollars per worker. Column (2): $0.60 \times 5 = 3.0$ thousand dollars per worker.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **4.** Suppose firms with better management are more productive and also provide more training. Assume the quality of a firm's management did not change over these years. Explain why this would make the estimate of $\beta_1$ in column (1) larger than the estimate in column (2).
        """,
        r"""
        In column (1), management quality is in the error term and is positively related to both training and productivity, so $\hat{\beta}_1$ is biased upward. In column (2), the firm fixed effects absorb it.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **5.** Using column (2), test $H_0\!: \beta_1 = 0$ against $H_1\!: \beta_1 \neq 0$ at the 1 percent significance level.
        """,
        r"""
        $t = 0.60 / 0.20 = 3.0 > 2.58$, so we reject $H_0$.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **6.** Give one example of an omitted factor that could still bias $\hat{\beta}_1$ in column (2), and explain why the firm fixed effects do not remove it.
        """,
        r"""
        The purchase of new machinery, which raises productivity and comes with more training. It changes over time within a firm, so the firm fixed effects do not absorb it.
        """,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="prob4"></a>
    ## Problem 4. Time fixed effects and two-way fixed effects

    Section 16.3 of the Lecture 16 notebook estimates four regressions on the 2020 to 2025 farm panel. Under "Which regression should we fit?" you can choose "Pooled OLS", "Farm (entity) fixed effects", "Season (time) fixed effects", or "Two-way fixed effects".
    """)
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **1.** Select each of the four regressions in turn and complete one row of the table below for each. In the second column, write the estimate of $\beta_1$. In the third column, check the box if $Z_i$ is part of the error term in the equation displayed above the chart. In the fourth column, check the box if $S_t$ is part of the error term.

        | Regression | Estimate of $\beta_1$ | $Z_i$ in the error term | $S_t$ in the error term |
        |:---|:---:|:---:|:---:|
        | Pooled OLS | | $\square$ | $\square$ |
        | Farm fixed effects | | $\square$ | $\square$ |
        | Season fixed effects | | $\square$ | $\square$ |
        | Two-way fixed effects | | $\square$ | $\square$ |
        """,
        r"""
        | Regression | Estimate of $\beta_1$ | $Z_i$ in the error term | $S_t$ in the error term |
        |:---|:---:|:---:|:---:|
        | Pooled OLS | $-0.04$ | $\boxtimes$ | $\boxtimes$ |
        | Farm fixed effects | $0.63$ | $\square$ | $\boxtimes$ |
        | Season fixed effects | $-0.20$ | $\boxtimes$ | $\square$ |
        | Two-way fixed effects | $0.30$ | $\square$ | $\square$ |
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **2.** Select "Season (time) fixed effects". The chart now draws one fitted line for each season. What does the vertical distance between two seasons' lines represent?
        """,
        r"""
        The difference between the two seasons' fixed effects, which is the change in yields common to all farms, such as the gain from improved seeds.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **3.** Each season's line slopes downward. Explain why.
        """,
        r"""
        Each line compares different farms in the same season. $Z_i$ (soil quality) is still in the error term, and farms with poorer soil apply more nitrogen.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **4.** Between 2020 and 2025, average nitrogen use across the 150 farms rose by 37 pounds per acre, and the average yield rose by 26.4 bushels per acre. Do two separate computations. First, use the two-way fixed effects estimate you recorded to compute how many bushels of the rise in the average yield are due to the rise in nitrogen use. Second, repeat the computation using the farm fixed effects estimate you recorded.
        """,
        r"""
        Two-way fixed effects: $0.30 \times 37 = 11.1$ bushels per acre. Farm fixed effects: $0.63 \times 37 \approx 23.3$ bushels per acre.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **5.** Explain why the regression with only farm fixed effects gives nitrogen too much credit for the rise in the average yield.
        """,
        r"""
        Seed quality ($S_t$) is still in the error term and rose over time together with nitrogen use, so the regression credits nitrogen with gains that came from better seeds.
        """,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="prob5"></a>
    ## Problem 5. Reading a panel regression table

    Use the regression table in Section 16.4 of the Lecture 16 notebook to answer the following questions.
    """)
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **1.** Using column (1), test $H_0\!: \beta_1 = 0$ against $H_1\!: \beta_1 \neq 0$ at the 5 percent significance level.
        """,
        r"""
        $t = -0.041 / 0.046 \approx -0.89$. Since $|t| < 1.96$, we fail to reject $H_0$.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **2.** A classmate concludes from the test in the previous question that nitrogen has no effect on corn yields. Explain why the estimate in column (1) should not be interpreted as the causal effect of nitrogen on corn yields.
        """,
        r"""
        The column (1) estimate is biased. Soil quality ($Z_i$) and seed quality ($S_t$) are both in the error term, and both are related to nitrogen use.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **3.** Using column (4), construct a 95 percent confidence interval for $\beta_1$. Does the interval contain the column (2) estimate of $\beta_1$?
        """,
        r"""
        $0.300 \pm 1.96 \times 0.038 = [0.226, 0.374]$. No, the column (2) estimate of $0.627$ is outside the interval.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **4.** Using column (4), compute the predicted change in yield when a farm applies 20 more pounds of nitrogen per acre.
        """,
        r"""
        $0.300 \times 20 = 6$ bushels per acre.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **5.** The $R^2$ is $0.947$ in column (2) and $0.955$ in column (4), so adding the season fixed effects barely changes the $R^2$. Explain why the season fixed effects should still be included in the regression.
        """,
        r"""
        The $R^2$ measures fit, not bias. Adding the season fixed effects changes $\hat{\beta}_1$ from $0.627$ to $0.300$, so leaving them out roughly doubles the estimated effect of nitrogen.
        """,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="prob6"></a>
    ## Problem 6. Using two-way fixed effects

    A researcher collects annual data on 150 cities for the 11 years from 2005 to 2015. The panel is balanced, so every city is observed in every year. For each city $i$ and year $t$, she observes the average concentration of fine particulate matter, $\text{Pollution}_{it}$, measured in micrograms per cubic meter, and $\text{Zone}_{it}$, an indicator equal to 1 if the city has a low-emission zone in place in year $t$. She estimates three regressions of $\text{Pollution}_{it}$ on $\text{Zone}_{it}$. Standard errors, clustered by city, are in parentheses.

    | | (1) | (2) | (3) |
    |:---|:---:|:---:|:---:|
    | $\text{Zone}_{it}$ | $-4.0$ | $-7.0$ | $-3.5$ |
    | | $(1.5)$ | $(1.2)$ | $(1.0)$ |
    | City fixed effects | No | Yes | Yes |
    | Year fixed effects | No | No | Yes |
    """)
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **1.** How many observations are in the panel?
        """,
        r"""
        $150 \times 11 = 1{,}650$ observations.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **2.** Column (3) is estimated with an intercept and indicator variables, as in Section 16.2 of the Lecture 16 notebook. How many city indicators and how many year indicators does the regression include?
        """,
        r"""
        149 city indicators and 10 year indicators, since one of each is left out.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **3.** Interpret the coefficient $-3.5$ in column (3) in words. Then test whether it is statistically significant at the 5 percent level.
        """,
        r"""
        A city's pollution is 3.5 micrograms per cubic meter lower on average when it has a low-emission zone, holding fixed city characteristics that do not change over time and factors common to all cities in a given year. $t = -3.5 / 1.0 = -3.5$ and $|t| > 1.96$, so it is statistically significant.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **4.** Adding city fixed effects moves the estimate from $-4.0$ in column (1) to $-7.0$ in column (2). Based on this change, do the cities that introduced low-emission zones have characteristics that make them more polluted or less polluted than other cities? Explain your answer.
        """,
        r"""
        More polluted. Without city fixed effects, cities with zones are compared with cleaner cities, which hides part of the reduction and pulls the estimate toward zero.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **5.** Pollution fell in all cities between 2005 and 2015 because of cleaner technology, and most low-emission zones were introduced in the later years. Explain why this makes the estimate in column (2) overstate the reduction in pollution caused by a low-emission zone.
        """,
        r"""
        The years with a zone are mostly later years, when pollution was lower everywhere, so the regression credits the zone with the decline caused by cleaner technology.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **6.** Explain how the year fixed effects in column (3) remove this bias.
        """,
        r"""
        They absorb the changes in pollution common to all cities in each year, including the decline from cleaner technology.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **7.** The estimate in column (3) can still be biased by an omitted factor that changes over time and affects some cities but not others. Give one example of such a factor that affects a city's pollution and is related to when the city introduces a low-emission zone.
        """,
        r"""
        A large factory closing in the same year that a city introduces its zone. It affects one city only and changes over time, so neither set of fixed effects absorbs it.
        """,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="prob7"></a>
    ## Problem 7. Prepare for the Tuesday quiz

    Review your problem set answers, your class notes, and the lecture notebooks on the course website. The quiz will be on Tuesday, December 1, the Tuesday after Thanksgiving. It will draw on the material covered by this problem set and the corresponding lecture notebooks.
    """)
    return


if __name__ == "__main__":
    app.run()
