# /// script
# requires-python = ">=3.14,<3.15"
# dependencies = [
#     "marimo>=0.23.3,<0.25",
# ]
# ///

import marimo

__generated_with = "0.25.2"
app = marimo.App(
    app_title="Stata Tutorial 7: Binary Dependent Variable Regressions",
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
                6. <a href="https://robert-french.github.io/Econometrics/apps/stataTutorials/Stata6PanelData.html" target="_self">Panel Data</a>
                7. **[Binary Dependent Variable Regressions](#top)**
                    1. [Picking up where we left off](#sec1)
                    1. [The linear probability model](#sec2)
                    1. [The probit and logit models](#sec3)
                    1. [Marginal effects](#sec4)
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
            mo.md('<a href="https://robert-french.github.io/Econometrics/apps/stataTutorials/Stata6PanelData.html" target="_self">← Stata Tutorial 6</a>'),
            mo.md('<a href="https://robert-french.github.io/Econometrics/" target="_self">Course home →</a>'),
        ],
        justify="space-between", align="center",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="top"></a>
    # Stata Tutorial 7: Binary Dependent Variable Regressions
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Contents

    7.1 [Picking up where we left off](#sec1)<br>
    7.2 [The linear probability model](#sec2)<br>
    7.3 [The probit and logit models](#sec3)<br>
    7.4 [Marginal effects](#sec4)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec1"></a>
    ## 7.1 Picking up where we left off

    In the sixth tutorial you built a panel dataset and estimated fixed effects regressions. This tutorial estimates the binary dependent variable regressions from Lecture 17.

    Open Stata, open `tutorial6.do`—the do-file you saved at the end of Tutorial 6—in the Do-file Editor, and run it from the top with the Execute (do) button. Then add a comment line at the bottom to mark the start of this tutorial's code.

    ```stata
    * Stata Tutorial 7
    ```

    For this tutorial we return to the dataset from Tutorial 1, which records each person's annual earnings, education, and age. Add this line to your do-file and rerun it.

    ```stata
    use "`dataFolder'/econ3300_educ_income_2024.dta", clear
    ```

    As in Tutorial 6, the `clear` option removes the data currently in Stata's memory before loading the file.

    Lecture 17 studies dependent variables that equal either 1 or 0. Our dataset does not contain one, because it records earnings as a dollar amount. Suppose that, instead of observing each person's earnings however, we only observed whether they earn at least \$64,000 a year, which is the median of `earnings` in our data. Surveys often record income in this way, by asking people which range their income falls in rather than for an exact amount. We will make this assumption for illustrative purposes throughout this tutorial, and create the binary variable ourselves. Add these lines to your do-file and rerun it.

    ```stata
    generate highEarner = (earnings >= 64000)
    tabulate education highEarner, row
    ```

    The first line works like the line that created `female` in Tutorial 3. The condition in parentheses is either true or false for each person, and `highEarner` equals 1 when it is true and 0 when it is false. The second line tabulates the two variables against each other, and the `row` option adds the percentage of each row that falls in each column.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <img src="https://robert-french.github.io/Econometrics/stata7tutorial/stata7_shot1_tabulate.png" alt="Two-way table of education and highEarner with row percentages" style="display:block;margin:0.5rem auto 1rem;width:379px;max-width:100%;">
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The bottom row of the table shows that 104 of the 200 people, or 52 percent, are high earners. The rows above it show how this share changes with education. About 7 percent of people with a high school diploma are high earners, compared with 26 percent of people with some college, 82 percent of people with a bachelor's degree, and 98 percent of people with a graduate degree. The share is close to 0 at one end and close to 1 at the other, and it rises most steeply in the middle. This is the S shape described in Section 17.2 of the Lecture 17 notebook.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec2"></a>
    ## 7.2 The linear probability model

    Section 17.1 of the Lecture 17 notebook explains that an OLS regression with a binary dependent variable is called a linear probability model. We can therefore estimate it with `regress`. Add this line to your do-file and rerun it.

    ```stata
    regress highEarner education age, vce(robust)
    ```

    As in Tutorials 3 and 4, this regression treats `education` as a variable that takes the values 1 through 4. The coefficient on `education` is 0.333. In a linear probability model, we multiply a coefficient by 100 to read it in percentage points. Moving up one education category is therefore associated with a probability of being a high earner that is about 33 percentage points higher on average, holding age fixed. The coefficient on `age` is 0.008, so each additional year of age is associated with a probability that is about 0.8 percentage points higher on average, holding education fixed.

    Let's use this regression's stored coefficient estimates, `_b[ ]`, which we first met in Section 5.3 of Tutorial 5, to compute two predicted probabilities. Add these lines to your do-file and rerun it.

    ```stata
    display _b[_cons] + _b[education] * 1 + _b[age] * 30
    display _b[_cons] + _b[education] * 4 + _b[age] * 50
    ```

    Stata stores the intercept under the name `_b[_cons]`. The first line computes the predicted probability for a 30-year-old with a high school diploma, for whom `education` equals 1, and Stata displays $-0.05$. The second line computes it for a 50-year-old with a graduate degree, for whom `education` equals 4, and Stata displays 1.11. Neither number can be a probability, because a probability must lie between 0 and 1. This is the weakness of the linear probability model described in Section 17.1.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec3"></a>
    ## 7.3 The probit and logit models

    The probit and logit models from Section 17.2 keep predicted probabilities between 0 and 1. Each has its own command, which we use in the same way as `regress`. Add this line to your do-file and rerun it.

    ```stata
    probit highEarner education age
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <img src="https://robert-french.github.io/Econometrics/stata7tutorial/stata7_shot2_probit.png" alt="probit highEarner education age output" style="display:block;margin:0.5rem auto 1rem;width:597px;max-width:100%;">
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    There are two new things to notice in this output.

    - Above the coefficient table, Stata prints several lines that begin with `Iteration`. As the second footnote of the Lecture 17 notebook explains, the probit model is estimated by maximum likelihood estimation instead of OLS. Stata searches for the coefficients in steps, and each of these lines reports one step.
    - The coefficient table has a column labelled `z` where the `regress` table has a column labelled `t`. We use it in the same way, to test the null hypothesis that a coefficient is zero.

    The coefficient on `education` is 1.354 and its z-statistic is 8.93. It is positive and statistically significant at the 1% level, so more education is associated with a higher probability of being a high earner. As Section 17.3 explains, we cannot read 1.354 as a change in the probability. It is the change in the index $z$.

    To compute a predicted probability, we calculate the index and apply the standard normal cumulative distribution function $\Phi$. In Stata this function is called `normal()`, so we do not need the standard normal table. Add this line to your do-file and rerun it.

    ```stata
    display normal(_b[_cons] + _b[education] * 1 + _b[age] * 30)
    ```

    For the 30-year-old with a high school diploma, Stata displays 0.010. The probit model predicts a probability of about 1 percent, where the linear probability model predicted $-0.05$.

    The logit model works in the same way. Add these lines to your do-file and rerun it.

    ```stata
    logit highEarner education age
    display invlogit(_b[_cons] + _b[education] * 1 + _b[age] * 30)
    ```

    The `invlogit()` function computes the logistic function $1 / (1 + e^{-z})$ from Section 17.2. The coefficient on `education` is now 2.397, almost twice as large as in the probit model. The predicted probability for the same person is nevertheless 0.017, or about 2 percent, which is close to the probit prediction. The coefficients differ because the two models measure the index on different scales.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec4"></a>
    ## 7.4 Marginal effects

    Section 17.3 of the Lecture 17 notebook shows that, in a probit or logit model, we measure how much the probability changes with a marginal effect, which is the change in the predicted probability when an independent variable increases by one unit.<sup><a id="fnref1" href="#fn1">1</a></sup> The stored estimates `_b[ ]` always come from the most recent regression, which is now the logit model, so we compute marginal effects from the logit model. Add these lines to your do-file and rerun it.

    ```stata
    display invlogit(_b[_cons] + _b[education] * 2 + _b[age] * 40)
    display invlogit(_b[_cons] + _b[education] * 3 + _b[age] * 40)
    display invlogit(_b[_cons] + _b[education] * 4 + _b[age] * 40)
    ```

    These lines compute the predicted probability of being a high earner for a 40-year-old at three levels of education. It is 0.279 with some college, 0.809 with a bachelor's degree, and 0.979 with a graduate degree.

    The marginal effect of moving from some college to a bachelor's degree is $0.809 - 0.279 = 0.530$, or 53 percentage points. The marginal effect of moving from a bachelor's degree to a graduate degree is $0.979 - 0.809 = 0.170$, or only 17 percentage points. A 40-year-old with a bachelor's degree already has a high predicted probability, and the fitted curve is flatter there. The linear probability model in Section 7.2 instead gave 33 percentage points for every step up in education. Because a marginal effect in a probit or logit model depends on where we start, we always report the starting values along with it.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The lines you added in this tutorial should look something like this, below the lines from the earlier tutorials already in your do-file.

    ```stata
    * Stata Tutorial 7

    use "`dataFolder'/econ3300_educ_income_2024.dta", clear
    generate highEarner = (earnings >= 64000)
    tabulate education highEarner, row

    regress highEarner education age, vce(robust)
    display _b[_cons] + _b[education] * 1 + _b[age] * 30
    display _b[_cons] + _b[education] * 4 + _b[age] * 50

    probit highEarner education age
    display normal(_b[_cons] + _b[education] * 1 + _b[age] * 30)

    logit highEarner education age
    display invlogit(_b[_cons] + _b[education] * 1 + _b[age] * 30)

    display invlogit(_b[_cons] + _b[education] * 2 + _b[age] * 40)
    display invlogit(_b[_cons] + _b[education] * 3 + _b[age] * 40)
    display invlogit(_b[_cons] + _b[education] * 4 + _b[age] * 40)
    ```

    Save your do-file under a new name, `tutorial7.do`, using **File > Save As** in the Do-file Editor.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(
        mo.md(
            "**Terms:** creating a binary variable from a condition with "
            "`generate`, two-way tables with row percentages using "
            "`tabulate` and the `row` option, the linear probability model "
            "with `regress`, the probit model with `probit`, the logit model "
            "with `logit`, the iteration lines printed during maximum "
            "likelihood estimation, the standard normal cumulative "
            "distribution function `normal()`, the logistic function "
            "`invlogit()`, the stored intercept `_b[_cons]`.\n\n"
            "**Habits:** read a linear probability model coefficient in "
            "percentage points; check whether its predicted probabilities "
            "fall outside 0 to 1; read only the sign and statistical "
            "significance of a probit or logit coefficient; compute a "
            "marginal effect as the difference between the predicted "
            "probabilities before and after a one-unit increase, and report "
            "the starting values; remember that "
            "`_b[ ]` refers to the most recent regression."
        ),
        title="Key terms and habits",
        kind="info",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---

    <span id="fn1" style="display:block;font-size:0.9rem;">**1.** Stata also has a command called `margins` that computes marginal effects after a regression. By default, it reports the effect of a very small change in a variable, averaged over everyone in the sample. This is close to, but not the same as, the effect of a one-unit increase from chosen starting values in Section 17.3, so its numbers will not match the ones we compute here. We do not use `margins` in this course. <a href="#fnref1" title="Back to text">&#8617;</a></span>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.hstack(
        [
            mo.md('<a href="https://robert-french.github.io/Econometrics/apps/stataTutorials/Stata6PanelData.html" target="_self">← Stata Tutorial 6</a>'),
            mo.md('<a href="https://robert-french.github.io/Econometrics/" target="_self">Course home →</a>'),
        ],
        justify="space-between", align="center",
    )
    return


if __name__ == "__main__":
    app.run()
