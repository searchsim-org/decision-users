# Forecasting a user’s next move

MATCH has 1,630 appointment proposals in 419 dialogues. We split by participant key. The four outcomes are acceptance, rejection or repair, clarification, and other or mixed replies. The released annotations are partly automatic. Lower four-class Brier scores mean less probability error. In the results, `prior` uses training frequencies, `text` uses supervised logistic regression, `lm` is Qwen3-8B and `dm` is Jebadiah 4B v2. We average both option orders after aligning labels.
