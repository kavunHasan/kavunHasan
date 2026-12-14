### Hi, I'm Hasan 👋

I build data and AI products end to end: getting the data, modelling it, **measuring whether it actually works**, and shipping something people can use.
My background is data science. These days I mostly use LLMs as one part of a product, and I always check them against real numbers.

#### Projects

**[hal-fiyat-radar](https://github.com/kavunHasan/hal-fiyat-radar)**: daily radar for Istanbul wholesale fruit & vegetable prices
1M+ rows from İBB open data, cleaned into ~100 products. Anomaly detection, 1–4 week forecasts that beat the naive baseline in a backtest, and a Turkish weekly summary where every number is checked against code. Updates itself every day with GitHub Actions.
[Live dashboard](https://kavunhasan.github.io/hal-fiyat-radar/)

**[turkish-question-eval](https://github.com/kavunHasan/turkish-question-eval)**: can an LLM judge tell a good interview question from a bad one?
577 Turkish interview questions. Near-duplicate detection with local embeddings (threshold tuned on known pairs), topic clusters, a rubric-based LLM judge and judge-vs-human agreement (weighted κ, Spearman).
[Demo](https://kavunhasan.github.io/turkish-question-eval/)

**[kobi-veri-asistani](https://github.com/kavunHasan/kobi-veri-asistani)**: ask a small business's data a question in Turkish
Text-to-SQL with a read-only guard and a 50-question execution-accuracy eval. Answers never contain a number the query didn't return. Demand forecasting and stock-out alerts on a synthetic agricultural dealer.
[Demo](https://kavunhasan.github.io/kobi-veri-asistani/)

**[turset-tarim-erplike](https://github.com/kavunHasan/turset-tarim-erplike)**: stock, sales and profit tracking that replaced a real fertilizer dealer's Excel sheets. Phone-friendly, runs on Supabase.

#### How I work
- An LLM's output only counts once it has been measured against something: a baseline, a human label or a backtest.
- I report limitations next to the results.
- I prefer free, boring infrastructure (static sites, GitHub Actions) until there's a reason not to.

#### Contact
kavunhasan@hotmail.com
