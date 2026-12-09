"""Narration and visual plan for the Quant Finance Masterclass.

Each chapter is a complete spoken lesson. The CI renderer turns these into
narrated Manim slides; edit this file to expand or correct the teaching.
"""
CHAPTERS = [
{
"title":"Probability, distributions and financial returns",
"formula":"r_t = ln(S_t / S_{t-1})",
"visual":"distribution",
"narration":"""Start with the probability space: the set of possible outcomes, the events we can ask about, and a probability measure assigning probabilities to those events. A random variable maps an outcome to a number. Its cumulative distribution function answers the question: what is the probability that the variable is no greater than a chosen threshold? Expectation is the probability-weighted average. Variance is the expected squared distance from that average. Covariance measures joint movement, while correlation rescales covariance; neither one establishes causality or captures every dependence pattern.

For a financial asset, the simple return is the ending price divided by the starting price, minus one. The log return is the natural logarithm of that ratio. Simple returns compound multiplicatively. Log returns add exactly across time, which makes them convenient in continuous-time models. For small returns they are close, but they are not interchangeable for large moves or precise portfolio accounting.

A Gaussian distribution is mathematically convenient, not a law of markets. Financial returns may have skewness, excess kurtosis, heavy tails and volatility clustering. Inspect quantiles, tail events, return autocorrelation and squared-return autocorrelation. Compare Gaussian, Student t and empirical distributions. Value at Risk is a quantile of loss; Expected Shortfall or Conditional Value at Risk describes average loss beyond that quantile, subject to the convention used.

Monte Carlo simulation turns assumptions into repeated experiments. Draw shocks, evolve the process and examine the resulting distribution. Standard error falls only with the square root of the number of independent paths: halving error usually requires four times as many paths. Fix seeds, test simulated moments against theory and report uncertainty."""
},
{
"title":"Brownian motion and stochastic calculus",
"formula":"dX_t = μ(X_t,t)dt + σ(X_t,t)dW_t",
"visual":"paths",
"narration":"""A standard Brownian motion starts at zero, has independent increments, and an increment over an interval of length delta t is normally distributed with mean zero and variance delta t. Its paths are continuous but almost surely nowhere differentiable. The typical random movement over a short interval scales with the square root of time, not time itself. This is why ordinary differential calculus is not enough.

A stochastic differential equation separates local movement into drift and diffusion. The drift coefficient describes conditional expected movement per unit time. The diffusion coefficient controls the scale of random variation. Brownian quadratic variation accumulates at the rate of elapsed time. In Itô calculations, dW squared behaves like dt, while dt squared and dt times dW vanish at the relevant order.

Itô's lemma is the chain rule for stochastic processes. If X follows a diffusion and f is a smooth function of X and time, then the differential of f includes a first-derivative term and an additional one-half times the second derivative times variance times dt. That second-derivative correction is fundamental. Apply Itô's lemma to the logarithm of a geometric Brownian price and the drift becomes mu minus one-half sigma squared. This is the bridge from price dynamics to log-return distributions.

Practise the derivation rather than memorising the result. Transform X into log X, X squared and an exponential function. Identify which terms are drift and which are diffusion. Check dimensions and units. A sign error in this step propagates into every later pricing equation."""
},
{
"title":"Geometric Brownian motion and Black–Scholes",
"formula":"dS/S = μdt + σdW",
"visual":"replication",
"narration":"""Geometric Brownian motion assumes proportional price changes with constant drift and volatility. Applying Itô's lemma to log price gives a normally distributed log return with mean mu minus one-half sigma squared times elapsed time and variance sigma squared times elapsed time. Consequently, the future price is lognormal. This is a useful benchmark, not a complete empirical description of markets.

Black–Scholes is fundamentally a no-arbitrage replication argument. Let V be an option price depending on the underlying price and time. Its stochastic differential contains a Brownian exposure proportional to the derivative of V with respect to the underlying. Form a portfolio of the option and the appropriate number of underlying shares so that the random term cancels locally. Under the model assumptions, the hedged portfolio is instantaneously riskless and must earn the risk-free rate.

This gives the Black–Scholes partial differential equation: time derivative of V, plus one-half sigma squared S squared times its second price derivative, plus r S times its first price derivative, minus r V, equals zero for a non-dividend-paying asset. The terminal condition is the option payoff. For a European call that payoff is the maximum of S minus K and zero.

The assumptions matter: frictionless continuous trading, constant volatility, continuous paths, idealised borrowing and hedging, and no arbitrage. Implied volatility is the volatility input that makes the model price match an observed option quote. It is a market convention, not a direct observation of future realised volatility. The smile is evidence against one constant volatility describing every strike and expiry."""
},
{
"title":"CEV: price-dependent volatility",
"formula":"dS_t = μS_tdt + σS_t^βdW_t",
"visual":"smile",
"narration":"""The constant-elasticity-of-variance model relaxes the constant percentage-volatility assumption by making the diffusion coefficient depend on a power of the asset price. In a common parameterisation, dS equals mu times S dt plus sigma times S raised to beta dW. The exponent beta controls how absolute diffusion responds to price. When beta is below one, percentage volatility tends to rise as price falls, creating a leverage-like skew.

Be careful: some papers define elasticity for variance rather than volatility, so exponents can differ by a factor of two. Always write the exact stochastic differential equation before interpreting a reported beta. Sigma's units also depend on beta and on the price scale.

CEV is parsimonious and can reproduce skew with a single structural relationship. But behaviour near zero matters. Depending on parameters, the origin may be attainable and boundary conditions become important. A naive Euler discretisation can cross into invalid regions or distort the process near zero. Choose a numerical scheme consistent with the model's boundary behaviour.

Compare CEV with Black–Scholes using the same contracts, filters and objective. Inspect residuals by strike and maturity, not only one aggregate error. Ask whether beta is stable across dates and whether the fitted dynamics remain sensible outside the calibration region. Better fit is useful only when it is stable and economically interpretable."""
},
{
"title":"Heston stochastic volatility",
"formula":"dv = κ(θ−v)dt + ξ√v dW₂",
"visual":"volatility",
"narration":"""Heston makes instantaneous variance stochastic. The asset price is driven by a Brownian shock scaled by the square root of variance. Variance follows a mean-reverting square-root process: kappa times theta minus current variance, multiplied by dt, plus xi times square root of variance times a second Brownian shock. The two shocks have correlation rho.

Theta is long-run variance. Kappa is the speed of mean reversion. Xi is volatility of variance. V zero is initial variance. Rho links price and variance shocks. Negative rho can represent the equity leverage effect: negative returns coincide with rising volatility. The square-root process is related to the Cox–Ingersoll–Ross process. The Feller condition, two kappa theta greater than xi squared, is a useful sufficient condition for zero not to be reached, though the implementation must still handle the boundary deliberately.

Heston can produce a volatility smile and term structure without assigning an independent volatility to every option. Its characteristic function has a semi-closed form, enabling efficient Fourier pricing. Yet calibration is often ill-conditioned because parameters compensate for one another. Use multiple starting points, parameter bounds, and stability checks across dates. Compare price-space and implied-volatility-space objectives. A low calibration error paired with wildly unstable parameters is a warning, not a victory."""
},
{
"title":"Characteristic functions and FFT pricing",
"formula":"φ(u) = E[e^{iuX}]",
"visual":"fourier",
"narration":"""The characteristic function of a random variable X is the expectation of the complex exponential e to the power i u X. It is the Fourier transform of the probability distribution. At zero it equals one, and when moments exist its derivatives encode moments. For log asset prices, a model may provide this function even when a convenient closed-form density is unavailable.

Fourier pricing uses the characteristic function to recover option values through an inversion integral. The Carr–Madan approach damps the call-price function so its transform is integrable, then evaluates the inversion numerically. The fast Fourier transform computes a grid of prices efficiently.

The grid introduces trade-offs. Frequency spacing and log-strike spacing are linked. A wider integration range can reduce truncation error but requires more points. Damping must be chosen so the transform exists and numerical conditioning remains acceptable. Interpolation maps grid prices to actual strikes. Check convergence by changing grid size, spacing, damping and truncation independently.

Validate against Black–Scholes, where benchmark prices are known, and against limiting parameter choices that should simplify a richer model. Check put-call parity, monotonicity in strike, convexity and sensible limiting values. Plot numerical errors across strikes and maturities. A smooth output is not proof that the Fourier implementation is correct."""
},
{
"title":"Merton jumps and the Bates model",
"formula":"d ln(S_t) = drift·dt + σdW_t + J_t dN_t",
"visual":"jumps",
"narration":"""A diffusion-only process has continuous paths. Markets can also reprice discontinuously after news, liquidity shocks or sudden changes in expectations. Merton jump diffusion adds a compound Poisson component to log prices. The Poisson intensity controls how frequently jumps arrive; the jump-size distribution controls their magnitude and direction. This changes tail probabilities and can matter especially for short-dated and out-of-the-money options.

The drift needs a compensator so the process has the intended expected growth under the chosen probability measure. Be explicit about whether parameters are physical-measure parameters used for forecasting or risk-neutral parameters used for pricing. They answer different questions and should not be casually mixed.

The Bates model combines Heston stochastic variance with jumps. It can represent both changing background volatility and discontinuous price moves. The flexibility comes at a cost: more parameters, harder calibration, more numerical failure modes and greater risk of overfitting. A richer model must justify itself through stable out-of-sample fit, improved hedging or risk forecasts, or a meaningful improvement in predictive scoring.

For simulation, draw jump counts from a Poisson distribution over each time step, then draw jump sizes. Combine these with the diffusion increment and apply the compensator consistently. For stochastic variance, choose a scheme that respects the square-root process. Test simulated moments, tails and option prices against analytical or benchmark cases. Shrink the time step and verify numerical convergence."""
},
{
"title":"Calibration and model comparison",
"formula":"θ̂ = arg min_θ Σᵢ wᵢ · lossᵢ(θ)",
"visual":"calibration",
"narration":"""Calibration estimates parameters by minimising a discrepancy between model and market option prices or implied volatilities. The objective must be explicit. Price errors give more weight to expensive options unless scaled. Volatility errors align with market quoting conventions but can behave poorly for illiquid contracts. Bid-ask spreads can scale residuals so a quote with a wide market does not dominate.

Filter stale, crossed and unreliable quotes before fitting. Use parameter bounds and transformations to keep parameters admissible. Run multiple starting points. Record the optimiser, tolerance, iteration limit, starting point, final objective, stopping condition and warnings. Refit across adjacent dates and inspect parameter drift. A visually smooth surface can hide unstable parameters.

Model comparison must separate fit, complexity and generalisation. Compare RMSE and MAE, but also residual patterns by maturity and moneyness, runtime, convergence failure and parameter stability. Keep a holdout period that did not influence model selection. Do not tune every detail and then report performance on the same data as independent evidence.

Monte Carlo experiments test whether an estimator can recover known truth. Simulate from a known parameter set, calibrate repeatedly, and examine bias, variance, confidence-interval coverage and failure frequency. Change one factor at a time: jump intensity, jump size, volatility of variance, observation noise or data frequency. Record failed fits. A reproducible negative result is more useful than an unexplained success."""
},
{
"title":"Predictive scoring, PIT and statistical comparison",
"formula":"PITₜ = Fₜ(yₜ)",
"visual":"diagnostics",
"narration":"""Option pricing asks for a risk-neutral price; predictive evaluation asks whether a model correctly describes future observations. Do not use one score for both tasks. If a model produces a predictive density, the log score evaluates the log density assigned to the realised observation. It rewards sharp forecasts only when they put probability in the right place, and it heavily penalises assigning tiny probability to what actually happens.

The probability integral transform maps each observation through its forecast cumulative distribution. Under a correctly specified continuous predictive distribution, PIT values should be uniform. A U-shaped histogram suggests under-dispersion; a hump can suggest over-dispersion; skew can indicate location bias. Serial dependence in PIT values suggests dynamics remain unexplained. A Kolmogorov–Smirnov statistic can compare the empirical PIT distribution with uniformity, but parameter estimation, dependence and repeated testing affect its interpretation.

To compare predictive models, use paired loss differences at the same dates. A Diebold–Mariano test asks whether the expected loss differential is zero, with a variance estimate that accounts for serial dependence when required. Model Confidence Set procedures retain models that cannot be statistically distinguished as best under the chosen loss and test design. Correct for multiple comparisons where appropriate. Report effect sizes and uncertainty, not just p-values. Most importantly, define the forecasting origin and information set so every forecast is genuinely out of sample."""
},
{
"title":"NIFTY options and implied-volatility surfaces",
"formula":"IV(K,T) = BS⁻¹(market price)",
"visual":"surface",
"narration":"""For NIFTY options, retain timestamp, underlying level, strike, expiry, call or put, bid, ask, volume and open interest where available. Keep rates, dividends and contract conventions explicit. Align underlying and option timestamps. Remove crossed quotes and observations that are stale or too wide to be informative. The last traded price is not automatically an executable midpoint.

Invert a pricing model to compute implied volatility for each valid quote. Use numerical bracketing and check intrinsic-value and upper-price bounds. Plot implied volatility against log-moneyness for each expiry. A smile or skew is a cross-section; a surface adds maturity. It summarises risk-neutral option prices, not a direct forecast of realised volatility.

Check put-call parity where its assumptions apply. Investigate calendar and butterfly arbitrage conditions before fitting a smooth surface. Interpolation should preserve economically meaningful shape constraints. Record the quote-selection rules because changing filters can materially change the surface.

The data pipeline is part of the model. A timestamp mismatch can create artificial skew. A stale underlying can create false implied volatility. A crossed market can produce nonsensical inversion. Validate every transformation with small fixtures and diagnostic plots before attempting a full historical sample."""
},
{
"title":"Dupire local volatility",
"formula":"σ²_loc(T,K) = 2·C_T / (K²·C_KK)  (zero carry form)",
"visual":"localvol",
"narration":"""Dupire local volatility asks what deterministic volatility function of time and price can reproduce an arbitrage-consistent option surface. In a simplified zero-carry setting, local variance is proportional to the maturity derivative of call price divided by strike squared times the second strike derivative. The full expression includes discounting and carry terms, so the exact convention must be documented.

The intuition is that option prices across strikes encode the risk-neutral distribution, while changes in maturity encode how that distribution evolves. Local volatility is the diffusion coefficient that reproduces the observed surface under a Markov diffusion model.

The numerical challenge is severe: derivatives amplify noise. A small wiggle in option prices can become a huge spike in local variance. Clean quotes, interpolate carefully, impose monotonicity and convexity in strike, and use stable finite differences or smooth parametric surfaces. Do not hide instability by clipping arbitrary values without reporting it.

Validate by simulating under the inferred local-volatility model and repricing the original options. Check stability under reasonable changes in smoothing, grid spacing and quote filters. A colourful volatility heatmap is not validation. Repricing accuracy and robustness are."""
},
{
"title":"Market microstructure and Hawkes processes",
"formula":"λ(t) = μ + Σᵢ αe^(−β(t−tᵢ))",
"visual":"hawkes",
"narration":"""Market microstructure studies how trades, quotes, cancellations, spreads, queue position and market impact turn trading interest into observed prices. Event-level data can include trade timestamps, direction, price, size, best bid and ask, depth and quote updates. Verify clock precision, event ordering, trade-sign conventions and exchange-specific rules before estimating anything.

A Hawkes process is self-exciting: an event temporarily increases the intensity of future events. In an exponential-kernel model, each event adds an effect that decays over time. The baseline intensity describes ordinary event arrival; alpha controls excitation strength; beta controls decay. The integrated excitation relative to decay is related to the branching ratio. If excitation is too strong, expected activity can become unstable.

A multivariate Hawkes process allows one event type to excite another. A market buy may increase the near-term intensity of more buys or quote changes. Estimate with likelihood methods and inspect residuals and time-rescaling diagnostics. Include intraday seasonality when baseline activity changes systematically through the trading day.

A good event-count fit may still miss cross-excitation or liquidity state. Test stability out of sample and compare against simpler inhomogeneous Poisson baselines. Do not mistake clustered events for a causal explanation."""
},
{
"title":"Order-flow imbalance, Kyle and Hasbrouck",
"formula":"ΔPₜ ≈ λ · OFₜ",
"visual":"impact",
"narration":"""Order-flow imbalance measures net supply and demand pressure near the best quotes. It can include market orders and changes in displayed bid and ask depth. Define the sampling horizon precisely. A signal measured per event is not directly comparable with one measured every second or every minute.

Test whether imbalance predicts short-horizon price changes after controlling for spread, volatility, depth, time of day and liquidity. Use chronological evaluation. If you use future quote changes to define the feature, you have built the answer into the predictor. A statistically significant coefficient does not automatically imply a profitable strategy.

Kyle's model links informed trading, noise trading, aggregate order flow and price impact. Its lambda coefficient measures price response per unit of order flow under the model assumptions. It is an interpretable framework, not a universal constant. Impact varies with liquidity, volatility, market design and sampling.

Hasbrouck-style vector autoregressive analysis studies how trades and quote revisions interact and how information is incorporated into prices over time. Impulse responses and variance decompositions can describe persistence and information content. Results depend on trade classification, sampling interval, stationarity and model specification.

Prediction is not profit. Transaction costs, queue priority, latency, adverse selection, inventory risk and capacity can erase an apparent edge. Evaluate net execution economics."""
},
{
"title":"Wasserstein distances and regime detection",
"formula":"W₁(P,Q) = ∫₀¹ |F⁻¹_P(u)−F⁻¹_Q(u)|du",
"visual":"wasserstein",
"narration":"""A market regime is a period in which statistical behaviour differs meaningfully: volatility, tail risk, liquidity, order-flow intensity or dependence may change. Define the regime using information that would genuinely have been available at the time. A label created after observing the entire future sample is useful for retrospective description, not for a live decision.

The Wasserstein distance compares probability distributions through the minimum cost of transporting probability mass from one distribution to another. In one dimension, the first-order distance can be written as the integral of the absolute difference between quantile functions. The second-order version aggregates squared quantile differences and takes a square root. This compares distribution shape and location, not only a small set of moments.

For regime detection, build rolling empirical distributions of returns or market-microstructure features. Compare the current window with a reference window or the immediately preceding window. Calibrate thresholds using historical or simulated null behaviour. Overlapping windows create dependence, heavy tails make estimates noisy and repeated testing inflates false alarms.

Evaluate detection delay, false-positive rate, robustness to window length and stability across assets. If you test many distances, windows and thresholds, account for multiple comparisons. In a WRG-style historical test, distinguish a continuous event-history process from a reset process: resetting history changes the model's memory, not merely the plot. Pair seeds across alternatives so differences are not dominated by simulation noise."""
},
{
"title":"Financial machine learning and Hunter–Guard",
"formula":"score = f(features); trade only if gate = 1",
"visual":"hunterguard",
"narration":"""Gradient-boosted trees model nonlinear relationships and interactions in structured data. Candidate features include lagged returns, realised volatility, spread, volume, order-flow imbalance, option-surface measures and regime scores. Every feature needs a timestamp and an explicit rule for when it becomes observable. Define the target just as carefully: next-period return, a volatility event, a drawdown threshold and net return after execution costs are different prediction problems.

Hunter–Guard separates entry and exit decisions. Hunter is a selective entry model: it decides when a new position is justified. Guard is a reactive exit model: it manages risk once exposure exists. A correlation or co-movement gate can block new entries when the portfolio becomes too concentrated. The architecture matters because the objective for entering a trade differs from the objective for exiting one.

Test the gate without allowing it to leak future correlation. Estimate correlations using only a trailing information window and document the update frequency. Examine threshold sensitivity and behaviour during sudden correlation spikes. For synthetic sentiment or random-feature injection, treat the experiment as a negative control. Random-feature injection is not automatically mathematically equivalent to ridge or Tikhonov regularisation. Verify the paper's exact construction and code.

Reconcile any threshold inconsistencies between the paper and implementation before claiming replication. Compare against simpler entry-only, exit-only and ungated baselines. Use purged time-series validation: remove training samples whose label intervals overlap the test period, then apply an embargo buffer. Fit preprocessing only on training folds. Evaluate turnover, slippage, costs, capacity and performance across regimes. A backtest that leaks information is not a result."""
},
{
"title":"Reproducible research and the complete synthesis",
"formula":"Data → Model → Estimate → Diagnose → Validate",
"visual":"pipeline",
"narration":"""The full research workflow begins with immutable raw data and a data dictionary. Record sources, timestamps, units, cleaning rules and missing-value treatment. Keep transformations deterministic. Store configuration separately from code. Fix random seeds where appropriate. Log model versions, parameter estimates, convergence status, runtime, data ranges and evaluation metrics.

Build small tests around mathematical identities and boundary cases before running large experiments. Test put-call parity, limiting behaviour, positivity constraints, characteristic-function normalisation, Monte Carlo convergence, simulated moments, and fold boundaries in time-series validation. Use benchmark parameter sets. Add regression tests so a code change cannot silently alter a known result.

The conceptual chain is now clear. Probability and stochastic calculus establish the language of uncertainty. Black–Scholes provides the no-arbitrage benchmark. CEV and Heston relax volatility assumptions. Merton and Bates add jumps. Characteristic functions and FFT methods make pricing efficient. Calibration and predictive diagnostics distinguish a fitted model from a credible one. NIFTY options connect the theory to market-implied distributions. Dupire local volatility reconstructs a diffusion from the surface. Hawkes, order-flow imbalance, Kyle and Hasbrouck describe event clustering and price impact. Wasserstein distances quantify distribution shifts. Financial machine learning combines signals, but only strict chronological validation can make the evidence believable.

The standard of mastery is not reciting definitions. Derive the core equation. Explain every assumption. Implement a small version from scratch. Test edge cases. Calibrate on defensible data. Compare against a simpler alternative. State exactly where the model fails. Reproduce the result from a clean checkout. That is quantitative research."""
}
]
