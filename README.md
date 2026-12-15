### Hey, I'm Hasan 

I build data products and LLM systems end to end, and I care most about one question: **does it actually work?**
I started out in data science. Now I ship the whole thing: pipeline, model, evaluation and the UI people use.

<samp>
<a href="#what-im-building">projects</a> ·
<a href="https://kavunhasan.github.io/hal-fiyat-radar/">live dashboard</a> ·
<a href="https://www.linkedin.com/in/kavunhasan/">linkedin</a> ·
<a href="mailto:kavunhasan@hotmail.com">email</a>
</samp>

### What I'm building

**LLM systems & evaluation**

- **[mevzuat-rag](https://github.com/kavunHasan/mevzuat-rag)**: ask Turkish legislation a question, get an answer where every sentence cites its article. Hybrid BM25 + dense search in Qdrant with cross-encoder reranking (Recall@5 97%), a tool-using agent that follows cross-references, a citation verifier, fine-tuned embeddings, FastAPI + Docker, and a CI gate on retrieval quality. · [demo](https://kavunhasan.github.io/mevzuat-rag/)
- **[turkish-question-eval](https://github.com/kavunHasan/turkish-question-eval)**: can an LLM judge tell a good interview question from a bad one? 577 Turkish questions, embedding-based near-duplicate detection, a rubric judge, and judge-vs-human agreement (weighted κ). · [demo](https://kavunhasan.github.io/turkish-question-eval/)
- **[kobi-veri-asistani](https://github.com/kavunHasan/kobi-veri-asistani)**: ask a small business's database questions in Turkish. Read-only text-to-SQL, a 50-question execution-accuracy eval, and answers that never contain a number the query didn't return. · [demo](https://kavunhasan.github.io/kobi-veri-asistani/)

**Data products**

- **[hal-fiyat-radar](https://github.com/kavunHasan/hal-fiyat-radar)**: Istanbul wholesale produce prices, every day. 1M+ rows of open data, anomaly detection, forecasts backtested against the naive baseline, and weekly summaries whose numbers are checked against the code. · [dashboard](https://kavunhasan.github.io/hal-fiyat-radar/)

**Shipped for a real business**

- **[turset-tarim-erplike](https://github.com/kavunHasan/turset-tarim-erplike)**: replaced a fertilizer dealer's Excel sheets with a phone-friendly stock, sales and profit tracker on Supabase.

<details>
<summary><b>Earlier work</b></summary>
<br>

- **[VolumeSetterWHand](https://github.com/kavunHasan/VolumeSetterWHand)**: control system volume with hand gestures (OpenCV + MediaPipe)
- **[iris-flower-EDA-CLS](https://github.com/kavunHasan/iris-flower-EDA-CLS)**: EDA and classification, where it all started

</details>

<table><tr>
<td valign="top" width="50%">

#### 🥕 This week at the Istanbul hal
<!-- hal starts -->
Week of 07 Dec – 13 Dec 2026, 70 products tracked.

| | Product | Price | Week |
|---|---|---:|---:|
| 🔺 | Havuç | 33,00 TL/kg | +%87,2 |
| 🔺 | Semizotu | 54,60 TL/kg | +%52,2 |
| 🔺 | Lahana (Kara) | 48,50 TL/kg | +%46,4 |
| 🔻 | Çilek | 338,20 TL/kg | −%20,3 |
| 🔻 | Erik | 39,75 TL/kg | −%4,5 |

[Full dashboard →](https://kavunhasan.github.io/hal-fiyat-radar/)
<!-- hal ends -->

</td>
<td valign="top" width="50%">

#### 🔨 Recently shipped
<!-- activity starts -->
- **[kavunhasan.github.io](https://github.com/kavunHasan/kavunhasan.github.io)**: [Jekyll'i kapat: _scenes klasörü yayınlansın](https://github.com/kavunHasan/kavunhasan.github.io/commit/079e99adad6769012a46adaa79c853a96f8bbc70) · 2026-12-14
- **[kavunhasan.github.io](https://github.com/kavunHasan/kavunhasan.github.io)**: [Portfolyo sitesi: projeler, ölçülen sonuçlar ve kaydırm…](https://github.com/kavunHasan/kavunhasan.github.io/commit/a1ec5b57e7af61a7182dfae3c098ea7bcb040c54) · 2026-12-14
- **[mevzuat-rag](https://github.com/kavunHasan/mevzuat-rag)**: [CI: declare lxml, explain the unpinned project install…](https://github.com/kavunHasan/mevzuat-rag/commit/319ed78b542f6345b9d66086e1cc1c2333dd129a) · 2026-12-14
- **[mevzuat-rag](https://github.com/kavunHasan/mevzuat-rag)**: [README: link the demo](https://github.com/kavunHasan/mevzuat-rag/commit/f042246a30a6450c4dbc1063edd48cca8fd392f9) · 2026-12-14
- **[tr-electricity-forecast](https://github.com/kavunHasan/tr-electricity-forecast)**: [Proje iskeleti ve EPİAŞ veri çekme istemcisi](https://github.com/kavunHasan/tr-electricity-forecast/commit/0e103b5e06347479a592d9fcad5864694e0680bc) · 2026-12-14
- **[kobi-veri-asistani](https://github.com/kavunHasan/kobi-veri-asistani)**: [README rewritten as a project page with screenshots; de…](https://github.com/kavunHasan/kobi-veri-asistani/commit/70ace356c2e5e96c90aaae451c626bb55040f8e0) · 2026-12-14
<!-- activity ends -->

</td>
</tr></table>

<sub>This README rebuilds itself every day with GitHub Actions: the price table comes from <a href="https://github.com/kavunHasan/hal-fiyat-radar">hal-fiyat-radar</a>'s live data, the activity list from my public repos. <a href="build_readme.py">How it works</a>.</sub>
