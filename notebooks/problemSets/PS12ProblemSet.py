# /// script
# requires-python = ">=3.14,<3.15"
# dependencies = [
#     "marimo>=0.23.3,<0.25",
# ]
# ///

import marimo

__generated_with = "0.24.0"
__preliminary__ = False
__description__ = "Problem Set 12 with worked solutions beneath each question."
app = marimo.App(
    app_title="Problem Set 12: Regressions in Stata and Binary Dependent Variables",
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
                '<h1 style="margin: 0.25em 0 0;"><a href="#top">Problem Set 12</a></h1>'
                '</div>'
            ),
            mo.md(
                r"""
                **Regressions in Stata and Binary Dependent Variables**

                - [Problem 0. Prepare before attempting the problems](#prob0)
                - [Problem 1. Nonlinear regressions in Stata](#prob1)
                - [Problem 2. Panel regressions in Stata](#prob2)
                - [Problem 3. The linear probability model](#prob3)
                - [Problem 4. The probit and logit models](#prob4)
                - [Problem 5. Marginal effects](#prob5)
                - [Problem 6. Prepare for the Tuesday quiz](#prob6)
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
    # Problem Set 12: Regressions in Stata and Binary Dependent Variables

    Due at the beginning of class on Tuesday, December 8.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="prob0"></a>
    ## Problem 0. Prepare before attempting the problems

    Before attempting the problems below, spend around 3 hours reviewing Stata Tutorials 5 and 6 and the Lecture 17 notebook on the course website, together with your class notes. Work through the tutorials in Stata and the interactive figure in the notebook as you read, and keep a list of anything you find difficult. Discuss the items on that list with your classmates, bring them to the peer mentors, or come to office hours. The problems below will go much more smoothly after this review.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="prob1"></a>
    ## Problem 1. Nonlinear regressions in Stata

    This problem uses the merged dataset from Stata Tutorial 5. Open `tutorial5.do`, the do-file you saved at the end of that tutorial, and run it from the top so that the merged dataset of 192 people is in Stata's memory. Add a comment line (using an asterisk) at the bottom to mark the start of this problem. For each question below, add the command to your do-file, run the file, and copy the numbers you need from the Results window.
    """)
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **1.** Run the command

        ```stata
        regress wage c.experience##c.experience education, vce(robust)
        ```

        which adds education to the quadratic regression in Section 5.3 of Tutorial 5. Write down the fitted regression.
        """,
        r"""
        $\widehat{\text{wage}} = 10.95 + 0.630 \times \text{experience} - 0.0074 \times \text{experience}^2 + 1.22 \times \text{education}$.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **2.** Adapt the two `display` lines in Section 5.3 of Tutorial 5 to compute the change in the predicted wage when experience rises from 10 to 11 years, and when it rises from 30 to 31 years, holding education fixed. Report both numbers and say what they tell you about the relationship between wages and experience.
        """,
        r"""
        About &#36;0.47 per hour from 10 to 11 years, and about &#36;0.18 per hour from 30 to 31 years. An additional year of experience is associated with a larger wage increase early in a career than later on.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **3.** Run the command

        ```stata
        regress earnings c.age##c.age, vce(robust)
        ```

        and use the output to test, at the 5 percent significance level, the null hypothesis that the relationship between annual earnings and age is linear. Report the t-statistic you use and your conclusion. As a reminder, the `P>|t|` column of Stata's coefficient table reports the p-value for the null hypothesis that a coefficient is zero.
        """,
        r"""
        The t-statistic on `c.age#c.age` is $-1.09$ and its p-value is $0.276$. Since the p-value is above $0.05$ (equivalently, $|t| < 1.96$), we fail to reject the null hypothesis that the relationship is linear.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **4.** Run the command

        ```stata
        regress lnWage stem experience, vce(robust)
        ```

        and interpret the coefficient on `stem` in a sentence.
        """,
        r"""
        The coefficient is $0.265$. Holding experience fixed, people in STEM jobs earn an hourly wage that is about $26.5$ percent higher on average than people in other jobs.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **5.** Run the command

        ```stata
        regress wage i.female##c.experience, vce(robust)
        ```

        and write down the fitted line for men and the fitted line for women, as in Section 5.5 of Tutorial 5.
        """,
        r"""
        Men: $\widehat{\text{wage}} = 17.38 + 0.278 \times \text{experience}$.

        Women: the intercept is $17.38 - 0.34 = 17.04$ and the slope is $0.278 + 0.008 = 0.286$, so $\widehat{\text{wage}} = 17.04 + 0.286 \times \text{experience}$.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **6.** Using the output from part 5, test at the 5 percent significance level the null hypothesis that wages rise with experience at the same rate for men and women. Report the t-statistic you use and your conclusion.
        """,
        r"""
        The t-statistic on the interaction term is $0.13$ and its p-value is $0.898$. Since the p-value is above $0.05$, we fail to reject the null hypothesis that the two slopes are equal.
        """,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="prob2"></a>
    ## Problem 2. Panel regressions in Stata

    This problem uses the panel from Stata Tutorial 6. Open `tutorial6.do`, the do-file you saved at the end of that tutorial, and run it from the top so that the panel of 792 observations is in Stata's memory. Add a comment line at the bottom to mark the start of this problem.
    """)
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **1.** Run the command

        ```stata
        tabstat wage stem, by(year) statistics(mean)
        ```

        and report the mean hourly wage and the share of people in a STEM job in 2021 and in 2024. Recall that the mean of a binary variable is the share of observations for which it equals 1.
        """,
        r"""
        The mean hourly wage was &#36;20.00 in 2021 and &#36;23.11 in 2024. The share of people in a STEM job was $20.7$ percent in 2021 and $33.3$ percent in 2024.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **2.** The regression with person fixed effects in Section 6.4 of Tutorial 6 gives a coefficient on `stem` of $3.05$. The two-way fixed effects regression in Section 6.5 gives $2.00$. Use your answer to part 1 to explain why the estimate in Section 6.4 is too high.
        """,
        r"""
        Wages and the share of people in STEM jobs both rose over these years. Without year fixed effects, the regression credits STEM jobs with some of the wage growth that was common to everyone.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **3.** Run the command

        ```stata
        regress wage stem i.year, vce(cluster id)
        ```

        which includes year fixed effects but no person fixed effects. Report the coefficient on `stem`.
        """,
        r"""
        The coefficient on `stem` is $6.11$.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **4.** The pooled regression in Section 6.3 of Tutorial 6 gives a coefficient on `stem` of $6.31$. Comparing it with your answer to part 3 and with the two estimates quoted in part 2, which is the larger source of omitted variable bias in the pooled regression: factors that are constant for a person over time, or factors that change over time for everyone? Explain.
        """,
        r"""
        Factors that are constant for a person over time. Adding year fixed effects alone moves the estimate only from $6.31$ to $6.11$, while adding person fixed effects alone moves it to $3.05$.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **5.** Run the command

        ```stata
        areg wage stem i.year, absorb(id) vce(robust)
        ```

        which is the regression in Section 6.5 of Tutorial 6 with `vce(robust)` in place of `vce(cluster id)`. Compare the coefficient on `stem` and its standard error with those in Section 6.5. Which standard error should we report, and why?
        """,
        r"""
        The coefficient is unchanged at $2.00$, but the standard error falls from $0.27$ to $0.20$. We should report the clustered standard error. The four observations on one person are not independent, and `vce(robust)` ignores this, so it understates the uncertainty.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **6.** Run the two commands

        ```stata
        generate lnWage = ln(wage)
        areg lnWage stem i.year, absorb(id) vce(cluster id)
        ```

        and interpret the coefficient on `stem` in a sentence.
        """,
        r"""
        The coefficient is $0.078$. Holding fixed everything that is constant about a person and everything that is common to all people in a year, working in a STEM job is associated with an hourly wage that is about $7.8$ percent higher on average.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **7.** The dataset from Tutorial 1 records each person's sex, which did not change between 2021 and 2024. Suppose we merged it into the panel and added the indicator `female` to the regression in part 6. Without running anything, explain why this would not change the coefficient on `stem`.
        """,
        r"""
        The person fixed effects already account for everything that is constant about a person over these years, including their sex. Adding `female` therefore gives the regression no new information, and the coefficient on `stem` stays the same.
        """,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="prob3"></a>
    ## Problem 3. The linear probability model

    Problems 3, 4, and 5 use the following example. A researcher has data on 2,000 loan applications that small businesses made to a bank. The dependent variable $\text{Approve}_i$ equals 1 if the bank approved application $i$ and 0 if the bank rejected it. There are three independent variables.

    - $\text{New}_i$ equals 1 if the business is less than two years old and 0 otherwise. We call a business that is at least two years old an established business.
    - $\text{Collateral}_i$ equals 1 if the business offered collateral for the loan and 0 otherwise. Collateral is an asset, such as equipment or a building, that the bank can take if the business does not repay the loan.
    - $\text{Late}_i$ is the number of late payments the business made on its existing debts in the past year.

    The table below reports three regressions of $\text{Approve}_i$ on these variables, with standard errors in parentheses.

    | | (1) Linear probability model | (2) Probit model | (3) Logit model |
    |:---|:---:|:---:|:---:|
    | New | $-0.12$ | $-0.45$ | $-0.75$ |
    | | $(0.02)$ | $(0.07)$ | $(0.12)$ |
    | Collateral | $0.16$ | $0.70$ | $1.20$ |
    | | $(0.02)$ | $(0.08)$ | $(0.14)$ |
    | Late | $-0.09$ | $-0.30$ | $-0.50$ |
    | | $(0.015)$ | $(0.05)$ | $(0.08)$ |
    | Constant | $0.86$ | $1.10$ | $1.80$ |
    | | $(0.02)$ | $(0.07)$ | $(0.12)$ |
    | Observations | 2,000 | 2,000 | 2,000 |

    This problem uses column (1) only.
    """)
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **1.** Interpret the coefficient on Collateral in a sentence.
        """,
        r"""
        Holding fixed whether the business is new and its number of late payments, an application with collateral is $16$ percentage points more likely to be approved on average than an application without collateral.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **2.** Compute the predicted probability of approval for a new business that offered no collateral and made two late payments.
        """,
        r"""
        $0.86 - 0.12 - 0.09 \times 2 = 0.56$.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **3.** Compute the predicted probability of approval for an established business that offered collateral and made no late payments.
        """,
        r"""
        $0.86 + 0.16 = 1.02$.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **4.** Explain what is wrong with your answer to part 3, and why the linear probability model can produce it.
        """,
        r"""
        A probability cannot be greater than 1. The linear probability model adds the same $0.16$ for collateral whatever the values of the other variables, so nothing stops its prediction from rising above 1.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **5.** Test, at the 1 percent significance level, the null hypothesis that the coefficient on Late is zero against the alternative that it is not zero.
        """,
        r"""
        $t = -0.09 / 0.015 = -6.0$. Since $|t| > 2.58$, we reject the null hypothesis.
        """,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="prob4"></a>
    ## Problem 4. The probit and logit models

    This problem uses the table in Problem 3. You will need the standard normal table in the appendix of the Lecture 4 notebook. Throughout, $\hat{z}$ denotes the estimated index from Section 17.2 of the Lecture 17 notebook. It is the single number we obtain by plugging a business's values of the independent variables into the estimated regression,

    $$
    \hat{z} = \hat{\beta}_0 + \hat{\beta}_1 \, \text{New} + \hat{\beta}_2 \, \text{Collateral} + \hat{\beta}_3 \, \text{Late},
    $$

    where the estimated coefficients come from column (2) for the probit model and from column (3) for the logit model. The index is not itself a probability. Each model converts it into the predicted probability of approval.
    """)
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **1.** Using column (2), compute the index $\hat{z}$ and the predicted probability of approval for a new business that offered collateral and made one late payment.
        """,
        r"""
        $\hat{z} = 1.10 - 0.45 + 0.70 - 0.30 = 1.05$. The predicted probability is $\Phi(1.05) = 1 - \Phi(-1.05) = 1 - 0.1469 = 0.8531$.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **2.** Using column (3), compute the index $\hat{z}$ and the predicted probability of approval for the same business.
        """,
        r"""
        $\hat{z} = 1.80 - 0.75 + 1.20 - 0.50 = 1.75$. The predicted probability is $\dfrac{1}{1 + e^{-1.75}} = \dfrac{1}{1 + 0.174} = 0.852$.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **3.** The coefficient on Collateral is $0.16$ in column (1), $0.70$ in column (2), and $1.20$ in column (3). A classmate concludes that the logit model finds a much larger effect of collateral on loan approval than the other two models. Explain why the three coefficients cannot be compared in this way.
        """,
        r"""
        The probit and logit coefficients are changes in the index $\hat{z}$, not changes in the probability, and the two models measure the index on different scales. Parts 1 and 2 show that the two models predict almost the same probability for the same business.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **4.** Using column (2), compute the predicted probability of approval for the business in Problem 3, part 3, an established business that offered collateral and made no late payments.
        """,
        r"""
        $\hat{z} = 1.10 + 0.70 = 1.80$. The predicted probability is $\Phi(1.80) = 1 - \Phi(-1.80) = 1 - 0.0359 = 0.9641$.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **5.** Explain why the probit model can never produce a predicted probability above 1, whatever the values of the independent variables.
        """,
        r"""
        $\Phi$ is a cumulative distribution function, so its output is itself a probability. It rises toward 1 as the index increases but never exceeds it.
        """,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="prob5"></a>
    ## Problem 5. Marginal effects

    Parts 1 to 3 of this problem use column (2) of the table in Problem 3.
    """)
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **1.** Compute the marginal effect of offering collateral on the probability of approval for a new business that made one late payment. You computed one of the two probabilities you need in Problem 4, part 1.
        """,
        r"""
        Without collateral, $\hat{z} = 1.10 - 0.45 - 0.30 = 0.35$ and $\Phi(0.35) = 1 - 0.3632 = 0.6368$. The marginal effect is $0.8531 - 0.6368 = 0.216$, or about $21.6$ percentage points.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **2.** Compute the marginal effect of offering collateral on the probability of approval for an established business that made no late payments. You computed one of the two probabilities you need in Problem 4, part 4.
        """,
        r"""
        Without collateral, $\hat{z} = 1.10$ and $\Phi(1.10) = 1 - 0.1357 = 0.8643$. The marginal effect is $0.9641 - 0.8643 = 0.100$, or about $10$ percentage points.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **3.** Offering collateral raises the index $\hat{z}$ defined in Problem 4 by $0.70$ for both businesses. Explain why the marginal effect in part 2 is nevertheless smaller than the marginal effect in part 1.
        """,
        r"""
        $\Phi$ is S-shaped. The established business starts from a predicted probability of $0.86$, where the curve is flatter because it is close to 1, so the same rise in the index gives a smaller rise in the probability.
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **4.** Open the chart at the end of Section 17.2 of the Lecture 17 notebook. For each model in the "Which model should we fit?" menu, move your mouse along the fitted line or curve and record the predicted probability of passing at 20, 25, and 30 hours of practice. Then compute the change in the predicted probability from 5 additional hours of practice, starting from 20 hours and starting from 25 hours.

        | Model | Predicted probability at 20 hours | Predicted probability at 25 hours | Predicted probability at 30 hours | Change in predicted probability, 20 to 25 hours | Change in predicted probability, 25 to 30 hours |
        |:---|:---:|:---:|:---:|:---:|:---:|
        | Linear probability | | | | | |
        | Probit | | | | | |
        | Logit | | | | | |
        """,
        r"""
        | Model | Predicted probability at 20 hours | Predicted probability at 25 hours | Predicted probability at 30 hours | Change in predicted probability, 20 to 25 hours | Change in predicted probability, 25 to 30 hours |
        |:---|:---:|:---:|:---:|:---:|:---:|
        | Linear probability | $0.50$ | $0.76$ | $1.02$ | $0.26$ | $0.26$ |
        | Probit | $0.50$ | $0.80$ | $0.95$ | $0.30$ | $0.15$ |
        | Logit | $0.50$ | $0.80$ | $0.94$ | $0.30$ | $0.14$ |
        """,
    )
    return


@app.cell(hide_code=True)
def _(qa):
    qa(
        r"""
        **5.** Which model in your table gives the same change in the predicted probability from both starting points? Explain why the other two models give a smaller change starting from 25 hours than starting from 20 hours.
        """,
        r"""
        The linear probability model, because its fitted line has the same slope everywhere. In the probit and logit models, the predicted probability at 25 hours is already $0.80$, and the fitted curves flatten as the probability approaches 1.
        """,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="prob6"></a>
    ## Problem 6. Prepare for the Tuesday quiz

    Review your answers to Problems 3 to 5, your class notes, and the Lecture 17 notebook on the course website. The quiz will be on Tuesday, December 8. It will draw only on binary dependent variable regressions, which are covered by Problems 3 to 5 and the Lecture 17 notebook. It will not include any questions on Stata.
    """)
    return


if __name__ == "__main__":
    app.run()
