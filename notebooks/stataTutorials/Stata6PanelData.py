# /// script
# requires-python = ">=3.14,<3.15"
# dependencies = [
#     "marimo>=0.23.3,<0.25",
# ]
# ///

import marimo

__generated_with = "0.25.2"
app = marimo.App(
    app_title="Stata Tutorial 6: Panel Data",
    css_file="../marimo-overrides.css",
)


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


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
                '</div>'
            ),
            mo.md(
                r"""
                <div style="font-weight: 700; font-size: 1.05em;">Stata Tutorials</div>

                1. <a href="https://robert-french.github.io/Econometrics/apps/stataTutorials/Stata1GettingStarted.html" target="_self">Getting Started with Stata</a>
                2. <a href="https://robert-french.github.io/Econometrics/apps/stataTutorials/Stata2DescribingRelationships.html" target="_self">Describing Data and Relationships</a>
                3. <a href="https://robert-french.github.io/Econometrics/apps/stataTutorials/Stata3SimpleRegression.html" target="_self">Simple Regression</a>
                4. <a href="https://robert-french.github.io/Econometrics/apps/stataTutorials/Stata4MultipleRegression.html" target="_self">Multiple Regression</a>
                5. <a href="https://robert-french.github.io/Econometrics/apps/stataTutorials/Stata5NonlinearRegression.html" target="_self">Nonlinear Regression</a>
                6. **[Panel Data](#top)**
                    1. [Picking up where we left off](#sec1)
                    1. [Appending more years of data](#sec2)
                    1. [A pooled regression](#sec3)
                    1. [Person fixed effects](#sec4)
                    1. [Year fixed effects](#sec5)
                7. <a href="https://robert-french.github.io/Econometrics/apps/stataTutorials/Stata7BinaryDependentVariables.html" target="_self">Binary Dependent Variable Regressions</a>
                """
            ),
        ],
        width="350px",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.hstack(
        [
            mo.md('<a href="https://robert-french.github.io/Econometrics/apps/stataTutorials/Stata5NonlinearRegression.html" target="_self">← Stata Tutorial 5</a>'),
            mo.md('<a href="https://robert-french.github.io/Econometrics/apps/stataTutorials/Stata7BinaryDependentVariables.html" target="_self">Stata Tutorial 7 →</a>'),
        ],
        justify="space-between", align="center",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="top"></a>
    # Stata Tutorial 6: Panel Data
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Contents

    6.1 [Picking up where we left off](#sec1)<br>
    6.2 [Appending more years of data](#sec2)<br>
    6.3 [A pooled regression](#sec3)<br>
    6.4 [Person fixed effects](#sec4)<br>
    6.5 [Year fixed effects](#sec5)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec1"></a>
    ## 6.1 Picking up where we left off

    In the fifth tutorial you merged a second dataset into your data and estimated nonlinear regressions. This tutorial builds a panel dataset and estimates the fixed effects regressions from Lectures 15 and 16.

    Open Stata, open `tutorial5.do`—the do-file you saved at the end of Tutorial 5—in the Do-file Editor, and run it from the top with the Execute (do) button. Then add a comment line at the bottom to mark the start of this tutorial's code.

    ```stata
    * Stata Tutorial 6
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec2"></a>
    ## 6.2 Appending more years of data

    The follow-up survey you merged in Tutorial 5 was the 2024 round of a survey that has interviewed the same 198 people every year since 2021. The three earlier rounds of the survey are stored in a second file. Click the link below to download it, and move it from your Downloads folder into the same `data` folder as your other datasets.

    <a href="https://robert-french.github.io/Econometrics/econ3300_followup_2021_2023.dta" download><strong>Download the dataset: econ3300_followup_2021_2023.dta</strong></a>

    As in Tutorial 5, let's see what the new file contains before using it. Add this line to your do-file and rerun it.

    ```stata
    describe using "`dataFolder'/econ3300_followup_2021_2023.dta"
    ```

    The file has 594 observations and the same five variables as the 2024 follow-up file: `id`, `year`, `experience`, `stem`, and `wage`. Each of the 198 people appears three times, once for each of the years 2021, 2022, and 2023.

    In Tutorial 5 we used `merge` to add new variables for the people already in our dataset. Here we want to add new observations of the same variables instead. The command for this is `append`. Add these lines to your do-file and rerun it.

    ```stata
    use "`dataFolder'/econ3300_followup_2024.dta", clear
    append using "`dataFolder'/econ3300_followup_2021_2023.dta"
    ```

    The first line loads the 2024 follow-up file on its own. We no longer need the merged dataset from Tutorial 5, and the `clear` option removes it from Stata's memory. The second line adds the 594 observations from 2021 to 2023 below the 198 observations from 2024, so our dataset now has 792 observations. Stata matches the variables in the two files by name, so both files must use the same variable names.

    Let's look at how the combined data are organized. Add these lines to your do-file and rerun it.

    ```stata
    sort id year
    list id year stem wage in 21/28, sepby(id)
    tabulate year
    ```

    The `sort` command puts the observations in order of `id` and, for each person, in order of `year`. The `list` command prints the values of the variables we name. Here `in 21/28` restricts the list to rows 21 through 28, and the `sepby(id)` option draws a line between one person and the next.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <img src="https://robert-french.github.io/Econometrics/stata6tutorial/stata6_shot1_list.png" alt="list output showing four yearly rows for person 6 and four for person 7" style="display:block;margin:0.5rem auto 1rem;width:333px;max-width:100%;">
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Each row is now one person in one year. Rows 21 through 24 follow person 6 from 2021 to 2024, and rows 25 through 28 follow person 7. These are the panel data described in Section 15.2 of the Lecture 15 notebook, where `id` identifies the entity $i$ and `year` identifies the time period $t$. Notice that `stem` can change from one year to the next. Person 6 moved into a STEM job in 2024, and person 7 did so in 2022. Every person is observed in every year, so this is a balanced panel.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec3"></a>
    ## 6.3 A pooled regression

    We would like to know how much working in a STEM job raises a person's hourly wage. Let's start by ignoring the panel structure and regressing `wage` on `stem` using all 792 observations. This is called a pooled OLS regression. Add this line to your do-file and rerun it.

    ```stata
    regress wage stem, vce(cluster id)
    ```

    Notice the option `vce(cluster id)`, which takes the place of `vce(robust)`. As the appendix of the Lecture 16 notebook explains, four observations on the same person are not four independent pieces of information, because a person who earns an unusually high wage in one year tends to do so in the other years too. Clustered standard errors allow for this. With panel data, we typically cluster by the variable that identifies the entity, which here is `id`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <img src="https://robert-french.github.io/Econometrics/stata6tutorial/stata6_shot2_regress_pooled.png" alt="regress wage stem output with standard errors clustered by id" style="display:block;margin:0.5rem auto 1rem;width:599px;max-width:100%;">
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Just above the coefficient table, Stata reports that the standard errors are adjusted for 198 clusters in `id`, one cluster for each person. The standard error on `stem` is 0.76. Had we used `vce(robust)`, it would have been 0.43, which understates how uncertain the estimate is.

    The coefficient on `stem` is 6.31, so people in STEM jobs earn about \$6.31 more per hour on average than people in other jobs. This need not be the effect of the job itself. People who work in STEM jobs may differ from other workers in ways that we do not observe and that would raise their wage in any job, such as their quantitative skills. If so, the pooled regression suffers from omitted variable bias.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec4"></a>
    ## 6.4 Person fixed effects

    As we saw in Section 15.4 of the Lecture 15 notebook, entity fixed effects control for characteristics of each entity that stay constant over time, whether we observe them or not. We could include these fixed effects using `i.id`, just as we used `i.education` to include education indicators in Tutorial 4. Doing so would add 197 indicator coefficients to the output table. Since our interest lies in the other coefficients, we use `areg` to estimate the same regression without displaying the entity fixed effects. Add the following line to your do-file and rerun it.

    ```stata
    areg wage stem, absorb(id) vce(cluster id)
    ```

    The `areg` command works like `regress`, with one addition. The `absorb(id)` option tells Stata to include a separate indicator for each value of `id`, which gives each person their own fixed effect.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <img src="https://robert-french.github.io/Econometrics/stata6tutorial/stata6_shot3_areg_person.png" alt="areg wage stem output absorbing id, with standard errors clustered by id" style="display:block;margin:0.5rem auto 1rem;width:597px;max-width:100%;">
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The top of the output reports `Absorbed variable: id` and `No. of categories = 198`, which confirms that the regression includes a binary indicator for each of the 198 people.

    The coefficient on `stem` falls from 6.31 to 3.05. The fixed effects regression compares a person's wage in the years they held a STEM job with the same person's wage in the years they did not. Anything that is constant about a person, including their skills, can therefore no longer bias the estimate. The $R^2$ rises from 0.23 to 0.94. As Section 16.4 of the Lecture 16 notebook warns, this is because the person indicators explain most of the differences in wages between people, not because STEM jobs do.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec5"></a>
    ## 6.5 Year fixed effects

    Person fixed effects do not account for factors that change over time. Wages rose for almost everyone between 2021 and 2024, and more of the people in our survey held STEM jobs in the later years. The regression in Section 6.4 may therefore attribute some of this general wage growth to STEM jobs.

    Section 16.2 of the Lecture 16 notebook accounts for factors like these with time fixed effects, which are a separate indicator for each time period. With only four years, we can add them using `i.year`. Add this line to your do-file and rerun it.

    ```stata
    areg wage stem i.year, absorb(id) vce(cluster id)
    ```

    With both person and year fixed effects, this is the two-way fixed effects regression from Section 16.3.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <img src="https://robert-french.github.io/Econometrics/stata6tutorial/stata6_shot4_areg_twoway.png" alt="areg wage stem i.year output absorbing id, with standard errors clustered by id" style="display:block;margin:0.5rem auto 1rem;width:594px;max-width:100%;">
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The coefficient on `stem` falls again, to 2.00. Holding fixed everything that is constant about a person and everything that affects all people in the same year, working in a STEM job is associated with an hourly wage that is about \$2.00 higher on average. Its t-statistic is 7.53, so the estimate is statistically significant at the 1% level.

    The rows labelled 2022, 2023, and 2024 under the `year` heading report the year fixed effects. Each one compares a year with 2021, the base category. The coefficient of 2.85 on 2024, for example, says that hourly wages were about \$2.85 higher in 2024 than in 2021 on average, holding fixed whether a person worked in a STEM job.

    Across the three regressions, the coefficient on `stem` fell from 6.31 to 3.05 to 2.00 as we accounted for more sources of omitted variable bias. This is the same progression as the regression table in Section 16.4. Keep in mind that a two-way fixed effects regression still does not account for factors that change over time for some people and not others. If people tend to move into a STEM job in the same year that they finish a degree, for example, the degree's effect on their wage is still attributed to the job.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The lines you added in this tutorial should look something like this, below the lines from the earlier tutorials already in your do-file.

    ```stata
    * Stata Tutorial 6

    describe using "`dataFolder'/econ3300_followup_2021_2023.dta"
    use "`dataFolder'/econ3300_followup_2024.dta", clear
    append using "`dataFolder'/econ3300_followup_2021_2023.dta"
    sort id year
    list id year stem wage in 21/28, sepby(id)
    tabulate year

    regress wage stem, vce(cluster id)

    areg wage stem, absorb(id) vce(cluster id)

    areg wage stem i.year, absorb(id) vce(cluster id)
    ```

    Save your do-file under a new name, `tutorial6.do`, using **File > Save As** in the Do-file Editor.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(
        mo.md(
            "**Terms:** adding observations from a second file with `append "
            "using`, ordering observations with `sort`, printing rows of the "
            "data with `list`, panel data with one row per person and year, "
            "balanced panel, pooled regression, clustered standard errors "
            "with `vce(cluster id)`, person fixed effects with `areg` and "
            "`absorb()`, year fixed effects with `i.year`, two-way fixed "
            "effects regression.\n\n"
            "**Habits:** use `merge` to add variables and `append` to add "
            "observations; sort and list a few rows to check how a panel is "
            "organized; cluster standard errors by the entity in panel data; "
            "compare the coefficient across the pooled, fixed effects, and "
            "two-way fixed effects regressions; do not read a high R-squared "
            "in a fixed effects regression as evidence about the variable of "
            "interest."
        ),
        title="Key terms and habits",
        kind="info",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.hstack(
        [
            mo.md('<a href="https://robert-french.github.io/Econometrics/apps/stataTutorials/Stata5NonlinearRegression.html" target="_self">← Stata Tutorial 5</a>'),
            mo.md('<a href="https://robert-french.github.io/Econometrics/apps/stataTutorials/Stata7BinaryDependentVariables.html" target="_self">Stata Tutorial 7 →</a>'),
        ],
        justify="space-between", align="center",
    )
    return


if __name__ == "__main__":
    app.run()
