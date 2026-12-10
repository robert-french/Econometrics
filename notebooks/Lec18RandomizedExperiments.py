# /// script
# requires-python = ">=3.14,<3.15"
# dependencies = [
#     "marimo>=0.23.3,<0.25",
#     "numpy",
# ]
# ///

import marimo

__generated_with = "0.25.2"
app = marimo.App(
    app_title="Lecture 18: Randomized Experiments",
    css_file="marimo-overrides.css",
)


@app.cell(hide_code=True)
def _():
    import marimo as mo
    import numpy as np

    return mo, np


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
                <div style="font-weight: 700; font-size: 1.05em;">Course Outline</div>

                1. <a href="https://robert-french.github.io/Econometrics/apps/Lec1Introduction.html" target="_self">Introduction</a>
                2. <a href="https://robert-french.github.io/Econometrics/apps/Lec2RandomVariables.html" target="_self">Random Variables</a>
                3. <a href="https://robert-french.github.io/Econometrics/apps/Lec3WorkingWithMultipleRandomVariables.html" target="_self">Multiple Random Variables</a>
                4. <a href="https://robert-french.github.io/Econometrics/apps/Lec4EstimationHypothesisTestingAndConfidenceIntervals.html" target="_self">Estimation and Hypothesis Testing</a>
                5. <a href="https://robert-french.github.io/Econometrics/apps/Lec5SimpleLinearRegression.html" target="_self">Simple Linear Regression</a>
                6. <a href="https://robert-french.github.io/Econometrics/apps/Lec6OLSAssumptionsForCausalInference.html" target="_self">OLS Assumptions for Causal Inference</a>
                7. <a href="https://robert-french.github.io/Econometrics/apps/Lec7InferenceInSimpleRegression.html" target="_self">Inference in Simple Regression</a>
                8. <a href="https://robert-french.github.io/Econometrics/apps/Lec8MultipleRegression.html" target="_self">Multiple Regression</a>
                9. <a href="https://robert-french.github.io/Econometrics/apps/Lec9ControlVariablesAndInference.html" target="_self">Control Variables and Inference</a>
                10. <a href="https://robert-french.github.io/Econometrics/apps/Lec10ReadingRegressionTables.html" target="_self">Reading Regression Tables</a>
                11. <a href="https://robert-french.github.io/Econometrics/apps/Lec11NonlinearRegressionPolynomials.html" target="_self">Nonlinear Regression: Polynomials</a>
                12. <a href="https://robert-french.github.io/Econometrics/apps/Lec12NonlinearRegressionLogarithms.html" target="_self">Nonlinear Regression: Logarithms</a>
                13. <a href="https://robert-french.github.io/Econometrics/apps/Lec13NonlinearRegressionInteractionTerms.html" target="_self">Nonlinear Regression: Interaction Terms</a>
                14. <a href="https://robert-french.github.io/Econometrics/apps/Lec14InternalAndExternalValidity.html" target="_self">Internal and External Validity</a>
                15. <a href="https://robert-french.github.io/Econometrics/apps/Lec15PanelDataI.html" target="_self">Panel Data I</a>
                16. <a href="https://robert-french.github.io/Econometrics/apps/Lec16PanelDataII.html" target="_self">Panel Data II</a>
                17. <a href="https://robert-french.github.io/Econometrics/apps/Lec17BinaryDependentVariableRegressions.html" target="_self">Binary Dependent Variable Regressions</a>
                18. **[Randomized Experiments](#top)**
                    1. [Random assignment](#sec1)
                    1. [The differences estimator](#sec2)
                    1. [Control variables in an experiment](#sec3)
                    1. [Threats to the validity of experiments](#sec4)
                19. <span class="soon">Quasi-Experiments</span>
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
            mo.md('<a href="https://robert-french.github.io/Econometrics/apps/Lec17BinaryDependentVariableRegressions.html" target="_self">← Lecture 17</a>'),
            mo.md('<a href="https://robert-french.github.io/Econometrics/pdf/Lec18RandomizedExperiments.pdf" target="_blank">Download PDF</a>'),
            mo.md('<span class="nav-soon">Lecture 19 (coming soon)</span>'),
        ],
        justify="space-between", align="center",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="top"></a>
    # Lecture 18: Randomized Experiments
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    # Same-page (#fragment) links must stay plain markdown links with no inline
    # style and no styled wrapper; see the note in Lec14.
    mo.md(r"""
    ## Contents

    18.1 [Random assignment](#sec1)<br>
    18.2 [The differences estimator](#sec2)<br>
    18.3 [Control variables in an experiment](#sec3)<br>
    18.4 [Threats to the validity of experiments](#sec4)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec1"></a>
    ## 18.1 Random assignment

    Does quitting social media make people happier? One way to investigate this question is to compare the well-being of people who have quit social media with that of people who have not. The problem is that people choose whether to quit social media, and those who quit may differ from those who do not in other ways that affect their well-being. If so, the first least squares assumption fails. Although the methods we have studied so far, such as including control variables and using panel data, can help address omitted variable bias, they do not always eliminate it.

    A *randomized experiment* addresses the omitted variable bias problem by using a lottery to determine who receives the *treatment*, whose causal effect we want to estimate. Assigning treatment by lottery is called *random assignment*. Participants assigned to receive the treatment form the *treatment group*, while those assigned not to receive it form the *control group*.

    Because the lottery does not depend on participants' characteristics, the two groups are alike in both observed and unobserved characteristics, on average. Although there may be some differences between the groups by chance, the only systematic difference between them is whether they are assigned to receive the treatment. This allows us to isolate the causal effect of the treatment.

    In 2018, four economists conducted such an experiment with Facebook users in the United States.<sup><a id="fnref1" href="#fn1">1</a></sup> About a third of the participants were randomly selected to receive \$102 in exchange for deactivating their Facebook accounts for four weeks. In this lecture notebook, we will use simulated data modeled on this experiment. Of 2,000 social media users, half are randomly selected to quit social media for one month. For now, we assume that everyone assigned to the treatment indeed quit social media while everyone else continues to use it. We observe two variables for each participant:

    - $\text{Quit}_i$ is a binary variable equal to 1 if person $i$ quits social media for the month and 0 otherwise.
    - $\text{WellBeing}_i$ is a continuous variable equal to person $i$'s score on a well-being survey conducted at the end of the month, measured on a scale from 0 to 100.
    """)
    return


@app.cell(hide_code=True)
def _(np):
    # Simulated experiment modeled on Allcott, Braghieri, Eichmeyer and
    # Gentzkow (2020): 2,000 social media users, half picked by lottery to
    # quit for one month. Quitting raises well-being at the end of the month
    # by exactly 3 points on a scale from 0 to 100.
    # Fixed seed: the prose quotes the estimates below. The seed was chosen so
    # that the estimate barely moves when the controls are added (3.07, 3.09).
    sm_n = 2000
    sm_effect = 3.0
    _rng = np.random.default_rng(942)
    # Characteristics measured before the lottery: well-being score, daily
    # minutes on social media (heavier users are less happy), and age.
    sm_before = np.clip(np.round(_rng.normal(60, 12, sm_n)), 20, 95)
    sm_mins = np.clip(
        np.round(_rng.gamma(4.0, 18.5, sm_n) - 0.6 * (sm_before - 60)), 15, 300
    )
    sm_age = _rng.integers(18, 66, sm_n).astype(float)
    # Well-being at the end of the month if the person does not quit.
    _base = (
        60 + 0.7 * (sm_before - 60) - 0.02 * (sm_mins - 74)
        + _rng.normal(0, 7, sm_n)
    )
    sm_assign = np.zeros(sm_n)
    sm_assign[_rng.permutation(sm_n)[: sm_n // 2]] = 1.0
    # Everyone the lottery picks quits (full compliance).
    sm_well = _base + sm_effect * sm_assign

    def sm_ols(y, cols):
        # OLS with an intercept and heteroskedasticity-robust standard errors.
        X = np.column_stack([np.ones(len(y))] + cols)
        b = np.linalg.solve(X.T @ X, X.T @ y)
        u = y - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        V = XtXi @ (X.T * u**2) @ X @ XtXi * len(y) / (len(y) - X.shape[1])
        r2 = 1.0 - (u @ u) / ((y - y.mean()) ** 2).sum()
        return {"b": b, "se": np.sqrt(np.diag(V)), "r2": float(r2)}

    return sm_age, sm_assign, sm_before, sm_mins, sm_ols, sm_well


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec2"></a>
    ## 18.2 The differences estimator

    When a treatment is randomly assigned, we can estimate its causal effect using a simple regression of the outcome on the binary treatment variable. Let $X_i$ denote a randomly assigned treatment and $Y_i$ denote the outcome of interest. Consider the regression model

    $$
    Y_i = \beta_0 + \beta_1 X_i + u_i.
    $$

    Because random assignment ensures that $X_i$ is independent of the other factors that affect $Y_i$, the first least squares assumption, $\mathbb{E}[u_i \mid X_i] = 0$, is satisfied. We can therefore interpret $\beta_1$ as the causal effect of the treatment.

    Recall from Lecture 5 that when $X_i$ is binary, the OLS estimator $\hat{\beta}_1$ is simply the difference between the average outcome in the treatment group and the average outcome in the control group. We call this the *differences estimator*. Under random assignment, the slope coefficient is

    $$
    \beta_1 = \mathbb{E}[Y_i \mid X_i = 1] - \mathbb{E}[Y_i \mid X_i = 0],
    $$

    which is the *average causal effect* of the treatment. The word "average" is important here; the treatment may affect different people in different ways, and we are estimating its effect on average.

    Returning to our social media experiment, if we regress $\text{WellBeing}_i$ on $\text{Quit}_i$ using OLS we obtain the predicted regression line

    $$
    \widehat{\text{WellBeing}} = 60.17 + 3.07 \, \text{Quit}.
    $$

    The intercept tells us that the average well-being score in the control group is 60.17. The slope coefficient tells us that the average score in the treatment group is 3.07 points higher. Because quitting social media was randomly assigned, we can interpret this difference as an estimate of the causal effect of quitting social media.

    To test the null hypothesis that $\beta_1 = 0$, we use the heteroskedasticity-robust standard error of 0.47 to compute the t-statistic, $3.07/0.47 \approx 6.53$. The corresponding p-value is less than 0.001, so we reject the null hypothesis at the 5 percent significance level. The 95 percent confidence interval is $3.07 \pm 1.96 \times 0.47 = [2.15,\; 3.99]$.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec3"></a>
    ## 18.3 Control variables in an experiment

    Random assignment allows us to estimate the causal effect of a treatment without including control variables. This is because random assignment ensures that the treatment is uncorrelated with the error term, satisfying the first least squares assumption. Nevertheless, there are two reasons why we might still want to include control variables in the difference regression.

    ### <span style="color:#0b68cb">Control variables reduce the standard error</span>

    Recall that control variables that help explain the outcome reduce the amount of variation in the error term. Because the treatment is randomly assigned, it is uncorrelated with participants' characteristics before the experiment. Including these characteristics as control variables should therefore have little effect on the estimated coefficient $\hat{\beta}_1$, but can reduce its standard error, allowing us to estimate the causal effect more precisely.

    Column (2) of the table includes two control variables measured before the treatment was randomly assigned: each person's well-being score and the number of hours they spend on social media each day.
    """)
    return


@app.cell(hide_code=True)
def _(sm_assign, sm_before, sm_mins, sm_ols, sm_well):
    # Column (1): no controls. Column (2): well-being and daily hours on
    # social media, both measured before the lottery.
    sm_fit1 = sm_ols(sm_well, [sm_assign])
    sm_fit2 = sm_ols(sm_well, [sm_assign, sm_before, sm_mins / 60.0])
    return sm_fit1, sm_fit2


@app.cell(hide_code=True)
def _(mo, sm_fit1, sm_fit2):
    def _stars(_t):
        _a = abs(_t)
        return "***" if _a > 2.576 else "**" if _a > 1.96 else "*" if _a > 1.645 else ""

    _pad = "padding:3px 15px;text-align:center;"
    _left = "padding:3px 15px;text-align:left;"

    def _cell(_fit, _j):
        if _j is None:
            return f"<td style='{_pad}'></td>"
        _b, _se = _fit["b"][_j], _fit["se"][_j]
        _num = f"{_b:.2f}".replace("-", "&minus;")
        return (
            f"<td style='{_pad}'>{_num}{_stars(_b / _se)}"
            f"<br><span style='color:#6b7280;'>({_se:.2f})</span></td>"
        )

    # (label, position of the coefficient in column 1, position in column 2)
    _spec = [
        ("Quit social media", 1, 1),
        ("Well-being before the lottery (points)", None, 2),
        ("Daily hours on social media before the lottery", None, 3),
        ("Constant", 0, 0),
    ]
    _rows = [
        f"<tr><td style='{_left}'>{_label}</td>"
        + _cell(sm_fit1, _j1) + _cell(sm_fit2, _j2) + "</tr>"
        for _label, _j1, _j2 in _spec
    ]
    _top = "border-top:1px solid rgba(120,120,120,0.6);"
    _rows.append(
        f"<tr><td style='{_left}{_top}'>Observations</td>"
        + f"<td style='{_pad}{_top}'>2,000</td>" * 2 + "</tr>"
    )
    _rows.append(
        f"<tr><td style='{_left}'>R²</td>"
        + "".join(f"<td style='{_pad}'>{_f['r2']:.3f}</td>" for _f in (sm_fit1, sm_fit2))
        + "</tr>"
    )

    _rule = "2px solid rgba(120,120,120,0.9)"
    _colhdr = "".join(
        f"<th style='{_pad}font-weight:600;'>({_i})</th>" for _i in (1, 2)
    )
    _table = (
        "<div style='overflow-x:auto;text-align:center;'>"
        f"<table style='display:inline-table;width:auto;border-collapse:collapse;"
        f"margin:1rem auto;font-size:0.9rem;line-height:1.25;text-align:left;"
        f"border-top:{_rule};border-bottom:{_rule};'>"
        "<thead>"
        "<tr><td></td><td colspan='2' style='text-align:center;"
        "padding:5px 0 3px;font-weight:600;'>Dependent variable: well-being score "
        "at the end of the month</td></tr>"
        "<tr><td style='border-bottom:1px solid rgba(120,120,120,0.6);'></td>"
        "<td colspan='2' style='border-bottom:1px solid rgba(120,120,120,0.6);'></td></tr>"
        f"<tr><td></td>{_colhdr}</tr>"
        "</thead>"
        f"<tbody>{''.join(_rows)}</tbody>"
        "</table></div>"
    )
    _note = mo.md(
        "<span style='display:block;margin:0.2rem auto 1rem;max-width:620px;"
        "font-size:0.85rem;line-height:1.45;color:#6b7280;text-align:center;'>"
        "Heteroskedasticity-robust standard errors are in parentheses. One star "
        "marks statistical significance at the 10% level, two stars mark statistical "
        "significance at the 5% level, and three stars mark statistical significance "
        "at the 1% level."
        "</span>"
    )
    mo.vstack([mo.md(_table), _note])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    As expected, adding these control variables has little effect on the estimated coefficient, which changes from 3.07 to 3.09, but substantially reduces its standard error, from 0.47 to 0.31.

    Notice that both control variables are measured before the treatment is assigned. This is important because a variable measured during the experiment, such as the amount of time a person spends with friends, may itself be affected by the treatment. Including such a variable could introduce bias rather than improve our estimate (recall the discussion of bad controls in Lecture 9).

    ### <span style="color:#0b68cb">Random assignment based on characteristics</span>

    Another reason to include control variables arises when researchers design an experiment in which the probability of receiving the treatment varies according to participants' observable characteristics.

    Suppose that 1,000 of the participants in our experiment are heavy social media users, who spend more than an hour a day on social media, and the remaining 1,000 are light social media users. Suppose we randomly select 70 percent of heavy users and 30 percent of light users to quit social media for one month. The table shows the average well-being score in each group at the end of the month.

    | | Treatment group | Control group | Difference |
    |:---|:---:|:---:|:---:|
    | Heavy users | 55 (700 people) | 52 (300 people) | 3 |
    | Light users | 67 (300 people) | 64 (700 people) | 3 |
    | All participants | 58.6 | 60.4 | $-1.8$ |

    Within each group, the average well-being score is 3 points higher among those who quit than among those who do not. However, when we combine the two groups, those who quit social media score only 1.8 points lower than those who do not quit. Why does this happen? Heavy social media users tend to have lower well-being scores than light users and are more likely to be assigned to the treatment group. The differences estimator therefore suffers from omitted variable bias, even though the treatment is randomly assigned within each group.

    We can address this problem by including a control variable for heavy social media use:

    $$
    \text{WellBeing}_i = \beta_0 + \beta_1 \, \text{Quit}_i + \beta_2 \, \text{Heavy}_i + u_i,
    $$

    where $\text{Heavy}_i$ equals 1 if person $i$ is a heavy user and 0 otherwise. By including this control variable, the regression effectively compares heavy users with other heavy users and light users with other light users. Since the treatment is randomly assigned within each group, these comparisons allow us to estimate its causal effect. In this example, we obtain $\hat{\beta}_1 = 3$.

    More generally, when the probability of receiving a treatment $X_i$ depends on an observable characteristic $W_i$, we can rely on the amended first OLS assumption introduced in Lecture 9:

    $$
    \mathbb{E}[u_i \mid X_i, W_i] = \mathbb{E}[u_i \mid W_i].
    $$

    In our example, this OLS assumption is satisfied because, among people with the same level of social media use (heavy or light), the treatment is randomly assigned and therefore unrelated to the other factors that affect well-being.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec4"></a>
    ## 18.4 Threats to the validity of experiments

    Although random assignment is a powerful tool for estimating causal effects, experiments are still subject to threats to internal and external validity. Recall from Lecture 14 that, when our question is causal, a study has *internal validity* if it provides an unbiased estimate of the causal effect for the population being studied. It has *external validity* if the results for the population being studied also apply to the population of interest.

    ### <span style="color:#0b68cb">Threats to internal validity</span>

    **1. Failure to randomize.** If researchers do not follow the random assignment procedure, the treatment and control groups may differ systematically in characteristics that affect the outcome. Suppose, for example, that the researchers allow participants who are particularly eager to quit social media to join the treatment group. If these participants tend to be happier even without quitting social media, our estimate of the causal effect of quitting, $\hat{\beta}_1$, will be biased upward.

    One way to check whether random assignment was successful is to compare the treatment and control groups in terms of characteristics measured before the treatment was assigned. We would expect these characteristics to be similar across the two groups, apart from differences that arise by chance.
    """)
    return


@app.cell(hide_code=True)
def _(mo, sm_age, sm_assign, sm_before, sm_mins, sm_ols):
    # Balance table: each characteristic regressed on the assignment, so the
    # difference and its robust t-statistic come from the same regression.
    _spec = [
        ("Well-being score", sm_before),
        ("Daily minutes on social media", sm_mins),
        ("Age (years)", sm_age),
    ]
    _lines = [
        "| Characteristic before the lottery | Treatment group | Control group | Difference | t-statistic |",
        "|:---|:---:|:---:|:---:|:---:|",
    ]
    for _label, _v in _spec:
        _f = sm_ols(_v, [sm_assign])
        _m0 = _f["b"][0]
        _d = _f["b"][1]
        _row = f"{_m0 + _d:.1f} | {_m0:.1f} | {_d:.2f} | {_d / _f['se'][1]:.2f}"
        _lines.append(f"| {_label} | " + _row.replace("-", "&minus;") + " |")
    mo.md("\n".join(_lines))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    All of the differences are small and statistically insignificant at the 5 percent significance level. This is reassuring, although we can only check for differences in characteristics that we observe.

    **2. Partial compliance.** So far, we have assumed that everyone assigned to quit social media actually quits for the entire month and everyone in the control group continues using it. This is called *full compliance*. In practice, some participants assigned to quit social media may continue using it, while some in the control group may decide to quit on their own. This is called *partial compliance*.

    Comparing those who actually quit with those who do not may introduce omitted variable bias, since participants choose whether to follow their assignment. We can instead compare participants based on their original treatment assignment. This preserves the benefits of random assignment but changes our research question. Rather than asking what effect quitting social media has on well-being, we ask what effect being assigned to quit social media has on well-being. This is called the *intent-to-treat effect*.

    Partial compliance was an issue in the actual Facebook experiment, where accounts in the treatment group were deactivated on only 90 percent of the occasions the researchers checked.

    **3. Attrition.** Participants sometimes leave an experiment before the outcome is measured. For example, suppose those in the treatment group who miss social media the most stop responding to the well-being survey. The remaining participants in the treatment group are disproportionately those who are happier without social media, resulting in an upward-biased estimate of the causal effect. This is called *attrition bias*.

    **4. Experimental effects.** Participants may behave differently because they know they are being studied. This is called an *experimental effect*, or *Hawthorne effect*. For example, participants assigned to quit may report higher well-being scores because they believe this is what the researchers expect to find. Our estimate would then capture changes in how participants report their well-being as well as any actual changes in their well-being.

    ### <span style="color:#0b68cb">Threats to external validity</span>

    **1. Nonrepresentative sample.** The participants in an experiment may differ from the population of interest. In the actual Facebook experiment, only people willing to deactivate their accounts for four weeks in exchange for about \$100 received the treatment. People who value Facebook more may be underrepresented in the experiment, and quitting may affect them differently.

    **2. Nonrepresentative program.** The treatment used in an experiment may differ from the policy or decision we are interested in. We may ultimately want to know the effect of permanently quitting Facebook, but asking participants to deactivate their accounts for four weeks is a more practical experiment to conduct. The effect of quitting permanently, however, may differ from the effect of quitting temporarily.

    **3. General equilibrium effects.** The effect of a treatment may change when it is applied to a larger population. In the Facebook experiment, most of the participants' friends continued using Facebook, so those who quit may have missed out on social interactions. If everyone quit Facebook, people might find other ways to interact, and the effect of quitting on well-being could be quite different. These changes in the effect of a treatment as it is implemented on a larger scale are called *general equilibrium effects*.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(
        mo.md(
            "**Terms:** randomized experiment, treatment, random assignment, treatment "
            "group, control group, differences estimator, average causal effect, partial "
            "compliance, intent-to-treat effect, attrition bias, experimental (Hawthorne) "
            "effect, general equilibrium effects.\n\n"

            "**Concepts:** Explain why random assignment makes the first least squares "
            "assumption hold and why a comparison of people who choose a treatment with "
            "people who do not is biased. Interpret the differences estimator as a "
            "difference between two group averages, and test whether the treatment has "
            "an effect.\n\n"
            "Explain why control variables measured before the treatment lower the "
            "standard error, and why we must control for a characteristic when the "
            "probability of treatment depends on it. Describe the four threats to "
            "internal validity and the three threats to external validity of an "
            "experiment, and say how partial compliance changes what the differences "
            "estimator measures."
        ),
        title="Key terms and concepts",
        kind="info",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---

    <span id="fn1" style="display:block;font-size:0.9rem;">**1.** The description and results of the actual experiment are from Hunt Allcott, Luca Braghieri, Sarah Eichmeyer, and Matthew Gentzkow, "The Welfare Effects of Social Media," *American Economic Review* 110(3), 2020. Every other number in this lecture comes from simulated data. <a href="#fnref1" title="Back to text">&#8617;</a></span>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.hstack(
        [
            mo.md('<a href="https://robert-french.github.io/Econometrics/apps/Lec17BinaryDependentVariableRegressions.html" target="_self">← Lecture 17</a>'),
            mo.md('<span class="nav-soon">Lecture 19 (coming soon)</span>'),
        ],
        justify="space-between", align="center",
    )
    return


if __name__ == "__main__":
    app.run()
