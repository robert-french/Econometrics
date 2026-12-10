# /// script
# requires-python = ">=3.14,<3.15"
# dependencies = [
#     "marimo>=0.23.3,<0.25",
#     "numpy",
#     "pandas",
#     "altair",
#     "scipy",
#     "pyarrow",
# ]
# ///

import marimo

__generated_with = "0.25.2"
app = marimo.App(
    app_title="Lecture 17: Binary Dependent Variable Regressions",
    css_file="marimo-overrides.css",
)


@app.cell(hide_code=True)
def _():
    import marimo as mo
    import numpy as np
    import pandas as pd
    import altair as alt
    from scipy import stats

    return alt, mo, np, pd, stats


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
                17. **[Binary Dependent Variable Regressions](#top)**
                    1. [The linear probability model](#sec1)
                    1. [The probit and logit models](#sec2)
                    1. [Marginal effects](#sec3)
                18. <a href="https://robert-french.github.io/Econometrics/apps/Lec18RandomizedExperiments.html" target="_self">Randomized Experiments</a>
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
            mo.md('<a href="https://robert-french.github.io/Econometrics/apps/Lec16PanelDataII.html" target="_self">← Lecture 16</a>'),
            mo.md('<a href="https://robert-french.github.io/Econometrics/pdf/Lec17BinaryDependentVariableRegressions.pdf" target="_blank">Download PDF</a>'),
            mo.md('<a href="https://robert-french.github.io/Econometrics/apps/Lec18RandomizedExperiments.html" target="_self">Lecture 18 →</a>'),
        ],
        justify="space-between", align="center",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="top"></a>
    # Lecture 17: Binary Dependent Variable Regressions
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    # Same-page (#fragment) links must stay plain markdown links with no inline
    # style and no styled wrapper; see the note in Lec14.
    mo.md(r"""
    ## Contents

    17.1 [The linear probability model](#sec1)<br>
    17.2 [The probit and logit models](#sec2)<br>
    17.3 [Marginal effects](#sec3)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec1"></a>
    ## 17.1 The linear probability model

    The dependent variables we have studied so far have been continuous. They have typically represented a quantity, such as a wage, a test score, or a crop yield. Sometimes, however, we want to answer a yes-or-no question. Did a learner driver pass their driving test? Did a bank approve a loan? Did a worker accept a job offer? We record the answer as a *binary dependent variable*, equal to 1 for yes and 0 for no.

    Throughout this lecture, we will use a survey of 500 people who took a driving test. For each test taker, we observe two variables:

    - $\text{Pass}_i$ is a binary variable that equals 1 if test taker $i$ passed the driving test and 0 if they failed.
    - $\text{Hours}_i$ is a continuous variable recording the number of hours they practiced driving before the test.

    In the survey, 44 percent of test takers passed, so the sample average of the $\text{Pass}_i$ variable is 0.44. Suppose we would like to know how the probability of passing changes with the hours of practice. We can estimate this relationship by regressing $\text{Pass}_i$ on $\text{Hours}_i$ using OLS:

    $$
    \text{Pass}_i = \beta_0 + \beta_1 \, \text{Hours}_i + u_i .
    $$

    With a binary dependent variable, we call this a *linear probability model*. At test taker $i$'s hours of practice, the height of the fitted line, $\hat{Y}_i$, gives the predicted *probability* that test taker $i$ passes. In the appendix, we formally show why the height of the fitted line corresponds to the probability of passing. The slope of the regression line, $\beta_1$, estimates how much that probability changes with each additional hour of practice. Multiplying the slope by 100 expresses the change in percentage points.

    For the test takers in our survey, the estimated equation is

    $$
    \widehat{\text{Pass}} = -0.54 + 0.052 \, \text{Hours}.
    $$

    After 15 hours of practice, the predicted probability of a test taker passing is $-0.54 + 0.052 \times 15 = 0.24$; the model predicts that about 24 percent of test takers with this much practice will pass. Each additional hour of practice is associated with a 5.2 percentage point increase in the predicted probability of passing. We can construct confidence intervals and test hypotheses just as we do in other OLS regressions.

    In the chart below, each dot represents one test taker. We spread the dots slightly around 1 (passed) and 0 (failed) so that overlapping observations are easier to see. The orange line gives the predicted probability of passing at each number of hours of practice.
    """)
    return


@app.cell(hide_code=True)
def _(np, stats):
    # Simulated survey of 500 people who took a driving test. Hours is the
    # number of hours they practiced beforehand; the true probability of
    # passing follows a probit curve, so the probit model is correctly
    # specified and the logit model is very close.
    # Fixed seed: the prose quotes the estimates below.
    _rng = np.random.default_rng(1707)
    _n = 500
    drv_hours = np.clip(np.round(_rng.normal(19.0, 5.0, _n), 1), 8.0, 32.0)
    _p_true = stats.norm.cdf(-3.0 + 0.15 * drv_hours)
    drv_pass = (_rng.uniform(size=_n) >= 1.0 - _p_true).astype(float)
    # Vertical jitter for display only, so overlapping dots stay visible.
    drv_jitter = _rng.uniform(-0.035, 0.035, _n)

    _X = np.column_stack([np.ones(_n), drv_hours])

    # Linear probability model: OLS.
    _b_lpm = np.linalg.solve(_X.T @ _X, _X.T @ drv_pass)

    # Probit and logit by maximum likelihood (Fisher scoring).
    def _mle(_kind):
        _beta = np.zeros(2)
        for _ in range(50):
            _xb = _X @ _beta
            if _kind == "probit":
                _p = stats.norm.cdf(_xb)
                _d = stats.norm.pdf(_xb)
            else:
                _p = 1.0 / (1.0 + np.exp(-_xb))
                _d = _p * (1.0 - _p)
            _w = _d**2 / (_p * (1.0 - _p))
            _score = _X.T @ (_d * (drv_pass - _p) / (_p * (1.0 - _p)))
            _step = np.linalg.solve((_X.T * _w) @ _X, _score)
            _beta = _beta + _step
            if np.abs(_step).max() < 1e-10:
                break
        return _beta

    drv_fits = {
        "Linear probability model": _b_lpm,
        "Probit model": _mle("probit"),
        "Logit model": _mle("logit"),
    }
    return drv_fits, drv_hours, drv_jitter, drv_pass


@app.cell(hide_code=True)
def _(alt, drv_hours, drv_jitter, drv_pass, pd):
    # Layers shared by the static chart in Section 17.1 and the interactive
    # chart in Section 17.2: the test takers, jittered slightly around 0 and 1,
    # and dashed guides at probabilities of 0 and 1.
    drv_xmin, drv_ymin = 7.0, -0.2
    drv_xsc = alt.Scale(domain=[drv_xmin, 33.0], nice=False)
    drv_ysc = alt.Scale(domain=[drv_ymin, 1.2], nice=False)
    drv_pts = (
        alt.Chart(pd.DataFrame({"hours": drv_hours, "passed": drv_pass + drv_jitter}))
        .mark_circle(size=16, opacity=0.3, color="#1f4e79")
        .encode(
            x=alt.X("hours:Q", scale=drv_xsc, title="Hours of practice before the test"),
            y=alt.Y("passed:Q", scale=drv_ysc, title="Passed the driving test (1 = yes, 0 = no)",
                    axis=alt.Axis(values=[0, 0.2, 0.4, 0.6, 0.8, 1.0])),
        )
    )
    drv_bounds = (
        alt.Chart(pd.DataFrame({"y": [0.0, 1.0]}))
        .mark_rule(color="#9aa5b1", strokeDash=[4, 3])
        .encode(y=alt.Y("y:Q", scale=drv_ysc))
    )
    return drv_bounds, drv_pts, drv_xmin, drv_xsc, drv_ymin, drv_ysc


@app.cell(hide_code=True)
def _(alt, drv_bounds, drv_fits, drv_pts, drv_xsc, drv_ysc, mo, np, pd):
    # Static chart: the data and the fitted linear probability model only.
    _b0, _b1 = drv_fits["Linear probability model"]
    _gx = np.array([8.0, 32.0])
    _line = (
        alt.Chart(pd.DataFrame({"hours": _gx, "p": _b0 + _b1 * _gx}))
        .mark_line(color="orange", size=3, clip=True)
        .encode(x=alt.X("hours:Q", scale=drv_xsc), y=alt.Y("p:Q", scale=drv_ysc))
    )
    _chart = alt.layer(drv_bounds, drv_pts, _line).properties(width=560, height=360)
    _caption = mo.md(
        "<span style='display:block;margin:0.2rem auto 1rem;max-width:560px;"
        "font-size:0.85rem;line-height:1.45;color:#6b7280;text-align:center;'>"
        rf"The fitted line is $\widehat{{\text{{Pass}}}} = {_b0:.2f} + {_b1:.3f} \, \text{{Hours}}$. "
        "The dashed lines mark probabilities of 0 and 1."
        "</span>"
    )
    mo.vstack([_chart, _caption], align="center")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The line describes how the probability of passing varies with hours of practice near the middle of the chart quite well. However, the line does a poor job of predicting whether someone passes after very few or very many hours of practice. Indeed, the line predicts that an individual will pass with a probability of $-0.02$ after 10 hours of practice and 1.02 after 30 hours. These predictions are clearly unreasonable as probabilities must always lie between $0$ and $1$! The rest of the lecture notebook introduces two models that fix this problem with the linear probability model.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec2"></a>
    ## 17.2 The probit and logit models

    In the linear probability model, each additional hour of practice increases the predicted probability of passing the test by the same number of percentage points. If we extend that line far enough, the predicted probability can exceed 1 or fall below 0. The probit and logit models keep predicted probabilities between 0 and 1 by computing them in two steps. The first step is to combine the independent variables into a single number called the *index*, which we denote by $z$:

    $$
    z = \beta_0 + \beta_1 X_1 + \dots + \beta_k X_k.
    $$

    The second step is to use a function $G$ to convert the index into the predicted probability that $Y=1$. Think of the index as a score. The score can take any value, but $G$ always turns the index into a probability between 0 and 1. A higher score gives a higher predicted probability. In our example, this means that a test taker with a higher index is more likely to pass the test.

    $$
    \mathbb{P}(Y=1 \mid X_1,\dots,X_k) = G(z).
    $$

    What should the function $G$ look like? First, its output must lie between 0 and 1. Second, it should rise with the score, since a higher score means that $Y=1$ is more likely. A curve that meets both requirements starts near 0, rises most steeply in the middle, and levels off near 1, like a horizontally-stretched letter S. This shape makes sense in our example, where an extra hour of practice changes the probability of passing very little for someone who is almost certain to fail or almost certain to pass, and much more for someone in between. The probit and logit models each use a different S-shaped curve for $G$.

    ### <span style="color:#0b68cb">The probit model</span>

    The *probit model* uses the standard normal cumulative distribution function (CDF), $\Phi$, as the $G$ function. We used the standard normal CDF to compute p-values in Lecture 4. Recall that $\Phi(z)$ is the area under the standard normal curve to the left of $z$. The probit model applies this function to the index. For our test takers, the estimated model is

    $$
    \widehat{\mathbb{P}}(\text{Pass} = 1 \mid \text{Hours}) = \Phi\big(-3.37 + 0.168 \, \text{Hours}\big).
    $$

    Return to the test taker with 15 hours of practice. First, calculate the index, $\hat{z} = -3.37 + 0.168 \times 15 = -0.85$. Next, find the area to the left of $-0.85$ in the standard normal distribution. The table in the appendix to Lecture 4 gives $\Phi(-0.85) = 0.1977$.<sup><a id="fnref1" href="#fn1">1</a></sup> Our predicted probability of passing is therefore about 20 percent.

    ### <span style="color:#0b68cb">The logit model</span>

    The *logit model* uses the CDF of the standard logistic distribution as the $G$ function. We can compute the probability directly on a calculator using

    $$
    \text{Logistic}(z) = \frac{1}{1 + e^{-z}} .
    $$

    When $z$ is large and negative, $e^{-z}$ is large, so $\text{Logistic}(z)$ is close to 0. When $z$ is large and positive, $e^{-z}$ is close to 0, so $\text{Logistic}(z)$ is close to 1. For our test takers, the estimated model is

    $$
    \widehat{\mathbb{P}}(\text{Pass} = 1 \mid \text{Hours}) = \text{Logistic}\big(-5.68 + 0.283 \, \text{Hours}\big).
    $$

    After 15 hours of practice, the estimated logit index is $\hat{z} = -5.68 + 0.283 \times 15 = -1.435$. Substituting this value into the logistic formula gives

    $$
    \text{Logistic}(-1.435) = \frac{1}{1 + e^{1.435}} = \frac{1}{1 + 4.200} = 0.192 .
    $$

    The logit model predicts a 19 percent probability of passing, close to the 20 percent we obtained with the probit model. The coefficients on hours look quite different because the two models measure the index on different scales. To compare what the models say about the relationship between practice and passing probabilities, we can compare how much each model's predicted probability changes over the same increase in hours practiced.

    The chart below shows the fitted models for our test takers. Choose a model from the menu and move your mouse along the fitted line or curve to read off the predicted probability at any number of hours. At 15 hours, the probit and logit models give the two probabilities we just computed. You can also move the sliders to choose your own values of $\beta_0$ and $\beta_1$ and see how the line or curve changes.<sup><a id="fnref2" href="#fn2">2</a></sup>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    # The checkbox and the two sliders update each other, which marimo only
    # allows through shared state. get_use_est says whether the chart uses the
    # estimated coefficients; get_reset is bumped whenever the sliders must be
    # rebuilt at the estimates. est_box mirrors the checkbox in a plain dict so
    # the sliders can read it without depending on the state, which would
    # rebuild them in the middle of a drag.
    get_use_est, set_use_est = mo.state(True)
    get_reset, set_reset = mo.state(0)
    est_box = {"checked": True}
    return est_box, get_reset, get_use_est, set_reset, set_use_est


@app.cell(hide_code=True)
def _(est_box, mo, set_use_est):
    # Switching models rebuilds the sliders at the new model's estimates (they
    # depend on model_pick) and checks the box again.
    def _to_estimates(_):
        est_box["checked"] = True
        set_use_est(True)

    model_pick = mo.ui.dropdown(
        options=["Linear probability model", "Probit model", "Logit model"],
        value="Linear probability model",
        label="Which model should we fit?",
        on_change=_to_estimates,
    )
    model_pick
    return (model_pick,)


@app.cell(hide_code=True)
def _(drv_fits, est_box, get_reset, mo, model_pick, set_use_est):
    # Rebuilt, at the estimates, when the model changes or the box is checked
    # again. This cell must not reference get_use_est (see the state cell).
    get_reset()
    _e0, _e1 = drv_fits[model_pick.value]
    _lo0, _hi0, _lo1, _hi1 = {
        "Linear probability model": (-1.0, 0.75, -0.05, 0.08),
        "Probit model": (-5.5, 1.0, -0.10, 0.25),
        "Logit model": (-8.0, 2.0, -0.15, 0.35),
    }[model_pick.value]
    # The upper limits on beta_0 are high enough that, with a negative beta_1,
    # a downward-sloping line or curve still crosses the hours in the chart.

    # The first slider move unchecks the box.
    def _moved(_):
        if est_box["checked"]:
            est_box["checked"] = False
            set_use_est(False)

    b0_slider = mo.ui.slider(
        start=_lo0, stop=_hi0, step=0.01, value=round(float(_e0), 2),
        label=r"$\beta_0$", show_value=True, on_change=_moved,
    )
    b1_slider = mo.ui.slider(
        start=_lo1, stop=_hi1, step=0.001, value=round(float(_e1), 3),
        label=r"$\beta_1$", show_value=True, on_change=_moved,
    )
    return b0_slider, b1_slider


@app.cell(hide_code=True)
def _(est_box, get_use_est, mo, set_reset, set_use_est):
    # Checking the box sends the sliders back to the estimates.
    def _toggled(_checked):
        est_box["checked"] = _checked
        set_use_est(_checked)
        if _checked:
            set_reset(lambda _n: _n + 1)

    use_est = mo.ui.checkbox(
        value=get_use_est(),
        label="Use the estimated coefficients",
        on_change=_toggled,
    )
    return (use_est,)


@app.cell(hide_code=True)
def _(b0_slider, b1_slider, mo, use_est):
    mo.hstack([use_est, b0_slider, b1_slider], justify="start", align="center", gap=2, wrap=True)
    return


@app.cell(hide_code=True)
def _(
    alt,
    b0_slider,
    b1_slider,
    drv_bounds,
    drv_fits,
    drv_pts,
    drv_xmin,
    drv_xsc,
    drv_ymin,
    drv_ysc,
    mo,
    model_pick,
    np,
    pd,
    stats,
    use_est,
):
    _pick = model_pick.value
    _e0, _e1 = drv_fits[_pick]
    # With the box checked, the chart uses the exact estimates, so the readout
    # matches the numbers quoted in the text. Otherwise it follows the sliders.
    _own = not use_est.value
    if _own:
        _b0, _b1 = round(b0_slider.value, 2) + 0.0, round(b1_slider.value, 3) + 0.0
    else:
        _b0, _b1 = _e0, _e1

    def _predict(_r, _c0, _c1):
        _z = _c0 + _c1 * _r
        if _pick == "Probit model":
            return stats.norm.cdf(_z)
        if _pick == "Logit model":
            return 1.0 / (1.0 + np.exp(-_z))
        return _z

    # The model on a fine grid of hours. The same grid drives the mouse-over
    # readout, which is handled entirely in the browser.
    _g = np.round(np.arange(8.0, 32.0001, 0.1), 1)
    _p = _predict(_g, _b0, _b1)
    # The estimated model, drawn for reference while the sliders are in use.
    _ref = (
        alt.Chart(pd.DataFrame({"hours": _g, "p": _predict(_g, _e0, _e1)}))
        .mark_line(color="#6b7280", size=2, strokeDash=[7, 4], clip=True)
        .encode(x=alt.X("hours:Q", scale=drv_xsc), y=alt.Y("p:Q", scale=drv_ysc))
    )
    _grid = pd.DataFrame({
        "hours": _g,
        "p": _p,
        "floor": drv_ymin,
        "left": drv_xmin,
        "label": [
            f"{_r:.1f} hours of practice: predicted probability {_q:.2f}"
            for _r, _q in zip(_g, _p)
        ],
    })
    _curve = (
        alt.Chart(_grid)
        .mark_line(color="orange", size=3, clip=True)
        .encode(x=alt.X("hours:Q", scale=drv_xsc), y=alt.Y("p:Q", scale=drv_ysc))
    )

    _hover = alt.selection_point(
        fields=["hours"], nearest=True, on="mouseover", clear="mouseout", empty=False,
    )
    _catch = (
        alt.Chart(_grid)
        .mark_point(opacity=0)
        .encode(x=alt.X("hours:Q", scale=drv_xsc))
        .add_params(_hover)
    )
    _vline = (
        alt.Chart(_grid)
        .mark_rule(color="#374151", strokeDash=[5, 3], clip=True)
        .encode(x=alt.X("hours:Q", scale=drv_xsc), y=alt.Y("floor:Q", scale=drv_ysc), y2="p:Q")
        .transform_filter(_hover)
    )
    _hline = (
        alt.Chart(_grid)
        .mark_rule(color="#374151", strokeDash=[5, 3], clip=True)
        .encode(x=alt.X("left:Q", scale=drv_xsc), x2="hours:Q", y=alt.Y("p:Q", scale=drv_ysc))
        .transform_filter(_hover)
    )
    _dot = (
        alt.Chart(_grid)
        .mark_circle(size=90, color="#374151", opacity=1, clip=True)
        .encode(x=alt.X("hours:Q", scale=drv_xsc), y=alt.Y("p:Q", scale=drv_ysc))
        .transform_filter(_hover)
    )
    _readout = (
        alt.Chart(_grid)
        .mark_text(align="left", baseline="top", fontSize=13, fontWeight="bold", color="#374151")
        .encode(x=alt.value(8), y=alt.value(8), text="label:N")
        .transform_filter(_hover)
    )

    _chart = alt.layer(
        drv_bounds, drv_pts, *([_ref] if _own else []),
        _curve, _vline, _hline, _dot, _readout, _catch,
    ).properties(width=560, height=360)

    if _own:
        # The student's own values: no hats, since these are not estimates.
        _shape = "line" if _pick == "Linear probability model" else "curve"
        _rhs = (
            f"{_b0:.2f} {'+' if _b1 >= 0 else '-'} {abs(_b1):.3f}"
            + r" \, \text{Hours}"
        )
        _lhs = r"\mathbb{P}(\text{Pass} = 1 \mid \text{Hours}) = "
        if _pick == "Linear probability model":
            _eq = "$" + _lhs + _rhs + "$"
            _half = (0.5 - _b0) / _b1 if _b1 != 0 else None
        elif _pick == "Probit model":
            _eq = "$" + _lhs + r"\Phi(" + _rhs + ")$"
            _half = -_b0 / _b1 if _b1 != 0 else None
        else:
            _eq = "$" + _lhs + r"\text{Logistic}(" + _rhs + ")$"
            _half = -_b0 / _b1 if _b1 != 0 else None
        _msg = (
            rf"The orange {_shape} uses the values of $\beta_0$ and $\beta_1$ you chose, "
            f"and the grey dashed {_shape} uses the estimated coefficients."
        )
        if _half is not None and 8.0 <= _half <= 32.0:
            _msg += (
                f" Your {_shape} gives a probability of 0.5 at {_half:.1f} hours of practice."
            )
    elif _pick == "Linear probability model":
        _eq = rf"$\widehat{{\text{{Pass}}}} = {_b0:.2f} + {_b1:.3f} \, \text{{Hours}}$"
        _msg = (
            f"The fitted line predicts a probability below 0 with fewer than about "
            f"{-_b0 / _b1:.1f} hours of practice and a probability above 1 with more "
            f"than about {(1.0 - _b0) / _b1:.1f} hours."
        )
    elif _pick == "Probit model":
        _eq = (
            rf"$\widehat{{\mathbb{{P}}}}(\text{{Pass}} = 1 \mid \text{{Hours}}) = "
            rf"\Phi({_b0:.2f} + {_b1:.3f} \, \text{{Hours}})$"
        )
        _msg = (
            "The fitted curve stays between 0 and 1 at every number of hours. It is steepest "
            "near the middle of the data and flattens out at very few and very many hours."
        )
    else:
        _eq = (
            rf"$\widehat{{\mathbb{{P}}}}(\text{{Pass}} = 1 \mid \text{{Hours}}) = "
            rf"\text{{Logistic}}({_b0:.2f} + {_b1:.3f} \, \text{{Hours}})$"
        )
        _msg = (
            "The fitted curve again stays between 0 and 1. Switch between the probit "
            "and logit models and the two curves are almost impossible to tell apart."
        )
    _caption = mo.md(
        "<span style='display:block;margin:0.2rem auto 1rem;max-width:560px;"
        "font-size:0.85rem;line-height:1.45;color:#6b7280;text-align:center;'>"
        + _eq + ". " + _msg + "</span>"
    )
    mo.vstack([_chart, _caption], align="center")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec3"></a>
    ## 17.3 Marginal effects

    In the linear probability model, the slope tells us directly how much the predicted probability changes for a one-unit increase in $X_1$, holding the other variables fixed. In probit and logit, $\beta_1$ gives the corresponding change in the index $z$. Because both choices of $G$ increase with $z$, the sign of the coefficient tells us the direction of the change in probability. In our example, the coefficients on hours are positive and so predict a higher probability of passing with more practice.

    In the probit and logit models, knowing how much higher the probability of passing is with more practice takes one more step. We must first choose starting values for the independent variables. Holding the other variables fixed, we compute the predicted probability at $X_1$ and at $X_1 + 1$, and subtract the first from the second. This difference is the *marginal effect* of $X_1$. It is the change in the predicted probability when $X_1$ increases by one unit:

    $$
    \widehat{\text{Marginal effect}} = G\big(\hat{\beta}_0 + \hat{\beta}_1 (X_1 + 1) + \dots + \hat{\beta}_k X_k\big) - G\big(\hat{\beta}_0 + \hat{\beta}_1 X_1 + \dots + \hat{\beta}_k X_k\big).
    $$

    Consider a test taker with 15 hours of practice. In the probit model, one more hour raises $\hat{z}$ from $-0.85$ to $-3.37 + 0.168 \times 16 = -0.68$. The predicted probability rises from $\Phi(-0.85) = 0.1977$ to $\Phi(-0.68) = 0.2483$. The marginal effect of an hour of practice is therefore about $0.051$, an increase of roughly 5 percentage points.

    Now consider a test taker with 10 hours of practice. One more hour raises $\hat{z}$ from $-1.69$ to $-1.52$, and the predicted probability from $\Phi(-1.69) = 0.0455$ to $\Phi(-1.52) = 0.0643$. The marginal effect is about $0.019$, an increase of only 2 percentage points. With so few hours of practice, the predicted probability of passing is still low and the probit curve is flatter. In the probit and logit models, a marginal effect therefore depends on the starting values. In the linear probability model, by contrast, it is 5.2 percentage points at every number of hours.

    The same subtraction gives the change in the predicted probability for a larger increase. For example, 5 additional hours of practice, from 15 to 20, raise $\hat{z}$ from $-0.85$ to $-3.37 + 0.168 \times 20 = -0.01$. The predicted probability rises from $0.1977$ to $\Phi(-0.01) = 0.4960$, an increase of about 30 percentage points.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(
        mo.md(
            "**Terms:** binary dependent variable, linear probability model, "
            "percentage point, index, maximum likelihood estimation, probit model, "
            "logit model, marginal effect.\n\n"

            "**Concepts:** Explain why the mean of a binary outcome is a probability. "
            "Interpret a linear probability model's slope in percentage points and explain "
            "why its predictions can fall outside the range from 0 to 1.\n\n"
            "For probit and logit, explain how a cumulative distribution function turns "
            "the index into a probability. Compute the index, then use the standard normal "
            "table for probit or the logistic formula for logit. Interpret the sign and "
            "statistical significance of the coefficient. To find a marginal effect, compare "
            "the predicted probabilities before and after a one-unit increase, and "
            "explain why the starting values matter."
        ),
        title="Key terms and concepts",
        kind="info",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---

    <span id="fn1" style="display:block;font-size:0.9rem;">**1.** That table lists only negative values of $z$. For a positive index, note that the standard normal curve has the same shape on both sides of 0, so the area to the right of $z$ equals the area to the left of $-z$. Because the total area under the curve is 1, $\Phi(z) = 1 - \Phi(-z)$. For example, $\Phi(0.85) = 1 - \Phi(-0.85) = 1 - 0.1977 = 0.8023$. <a href="#fnref1" title="Back to text">&#8617;</a></span>

    <span id="fn2" style="display:block;font-size:0.9rem;">**2.** Because $G$ is not a straight line, we cannot estimate the coefficients of the probit and logit models by OLS. Statistical software instead uses *maximum likelihood estimation*, which chooses the coefficients that make the pattern of zeros and ones we observe in the data as likely as possible. The details are beyond the scope of this course. The output looks like that of any other regression, with a coefficient estimate and a standard error for each independent variable, so we can test hypotheses and construct confidence intervals as before. <a href="#fnref2" title="Back to text">&#8617;</a></span>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    # One paragraph per vstack item so the accordion's spacing follows the
    # uniform gap, as in the Lecture 15 and 16 appendices. Equations are
    # rendered as \displaystyle inline math in a styled block instead of $$
    # display math, whose default margins are too large inside the accordion.
    _bonus = mo.md(r"""This appendix is optional and will not be tested.""")

    _a1 = mo.md(r"""**Why the fitted line gives a probability.** The same reasoning that connects the sample average of $Y$ to the share of test takers who pass the test also applies when we look only at test takers who practice a given number of hours. In the population, the conditional expectation $\mathbb{E}[Y \mid X]$ is therefore the probability that a test taker who practices that many hours passes the test. To see why, recall that $Y = 0$ if the test taker fails the test and $Y = 1$ if the test taker passes. Applying the expected value formula from Section 2.3 of Lecture 2 to these two possible outcomes gives""")
    _eqa = mo.md(
        r"""<span style='display:block;text-align:center;margin:0.8rem auto 0.25rem;'>$\displaystyle \mathbb{E}[Y \mid X] = 0 \cdot \mathbb{P}(Y = 0 \mid X) + 1 \cdot \mathbb{P}(Y = 1 \mid X) = \mathbb{P}(Y = 1 \mid X).$</span>"""
    )
    _a2 = mo.md(r"""The regression line $\beta_0 + \beta_1 X$ therefore models the probability that a test taker passes the test as a linear function of the number of hours they practice. This is why we call it a *linear probability model*.""")

    _p1 = mo.md(r"""**Odds and log-odds.** We used differences in predicted probabilities to interpret the logit model in Section 17.3. To interpret the coefficient itself, it helps to express the same probabilities in terms of *odds*. To find the odds of an event, divide the probability that it happens by the probability that it does not.""")
    _eq1 = mo.md(
        r"""<span style='display:block;text-align:center;margin:0.8rem auto 0.25rem;'>$\displaystyle \text{Odds} = \frac{\mathbb{P}(Y = 1 \mid X)}{1 - \mathbb{P}(Y = 1 \mid X)}.$</span>"""
    )
    _p2 = mo.md(r"""If a test taker has an 80 percent probability of passing, the odds of passing are $0.80 / 0.20 = 4$, or four to one. Passing is four times as likely as failing. At a probability of 50 percent, passing and failing are equally likely, so the odds are one to one.""")

    _p3 = mo.md(r"""In the logit model, the probability that $Y = 1$ is $1 / (1 + e^{-z})$, where $z = \beta_0 + \beta_1 X_1 + \dots + \beta_k X_k$. The probability that $Y = 0$ is the remainder, $e^{-z} / (1 + e^{-z})$. When we divide the first probability by the second, the common denominator cancels and the odds simplify to $e^{z}$. Taking the natural logarithm gives the *log-odds*.""")
    _eq2 = mo.md(
        r"""<span style='display:block;text-align:center;margin:0.8rem auto 0.25rem;'>$\displaystyle \ln\left(\frac{\mathbb{P}(Y = 1 \mid X)}{1 - \mathbb{P}(Y = 1 \mid X)}\right) = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \dots + \beta_k X_k.$</span>"""
    )
    _p4 = mo.md(r"""The log-odds equal the index $z$. Holding the other variables fixed, a one-unit increase in $X_1$ changes the log-odds by $\beta_1$ and multiplies the odds by $e^{\beta_1}$. In our example, each additional hour of practice is associated with a 0.283 increase in the log-odds of passing. Since $e^{0.283} \approx 1.33$, the predicted *odds* of passing rise by about 33 percent at any starting number of hours. The corresponding change in *probability* depends on the starting number of hours, as we saw in Section 17.3.""")

    _p5 = mo.md(r"""Applied studies, especially in medicine and public health, often report results in terms of odds or log-odds. Marginal effects instead describe the same model through changes in the predicted probability, measured in percentage points, which are often easier to interpret.""")

    mo.accordion({
        "## Appendix": mo.vstack(
            [_bonus, _a1, _eqa, _a2, _p1, _eq1, _p2, _p3, _eq2, _p4, _p5],
            gap=1,
        ),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.hstack(
        [
            mo.md('<a href="https://robert-french.github.io/Econometrics/apps/Lec16PanelDataII.html" target="_self">← Lecture 16</a>'),
            mo.md('<a href="https://robert-french.github.io/Econometrics/apps/Lec18RandomizedExperiments.html" target="_self">Lecture 18 →</a>'),
        ],
        justify="space-between", align="center",
    )
    return


if __name__ == "__main__":
    app.run()
