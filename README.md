<table>
<tr>
<td width="54%" valign="middle">

# Naresh Kumar

I study **Data Science at FAST-NUCES Karachi**. I build voice agents, forecast air pollution in Karachi and test how data quality affects predictions.

[**Explore my 3D portfolio ↗**](https://nareshkumar17.netlify.app/) · [Résumé](https://nareshkumar17.netlify.app/resume.pdf)

[LinkedIn](https://www.linkedin.com/in/naresh-kumar-ds) · [Email](mailto:wdnaresh@gmail.com) · [3D contributions](#3d-contribution-graph)

</td>
<td width="46%" align="center">

<a href="https://nareshkumar17.netlify.app/">
  <img src="https://raw.githubusercontent.com/Naresh-Kumar17/portoflio_naresh/main/docs/preview/orbit.gif" width="100%" alt="Open Cosmos, an interactive constellation of my projects and skills" />
</a>

[**Cosmos**](https://nareshkumar17.netlify.app/) · [How I built it](https://github.com/Naresh-Kumar17/portoflio_naresh)

</td>
</tr>
</table>

## Featured projects

<table>
<tr>
<td width="50%" valign="top">

### 🎙️ [Lumora Clinical Voice Agent](https://github.com/Naresh-Kumar17/Voice_Agent)

A voice receptionist that checks a doctor's calendar, books appointments and handles changes during a call.

`LiveKit` `FastAPI` `Deepgram` `ElevenLabs`

<details>
<summary><strong>What if the 9:30 slot is taken?</strong></summary>

In two test calls, the same slot is busy. One caller accepts another time. The other can only make 9:30, so the agent should end the call without booking. The tests check both outcomes.

[Read the call scenarios](https://github.com/Naresh-Kumar17/Voice_Agent/blob/main/evaluation/scenarios/scenario_definitions.py)

</details>

[Explore the evaluation suite →](https://github.com/Naresh-Kumar17/Voice_Agent/tree/main/evaluation)

</td>
<td width="50%" valign="top">

### 🩺 [Dataset Doctor](https://github.com/Naresh-Kumar17/Dataset-Doctor)

A toolkit that flags data leakage, compares fixes against a baseline and exports the cleaning steps as Python.

`pandas` `scikit-learn` `FastAPI` `MCP`

<details>
<summary><strong>Can you spot the data leak?</strong></summary>

A delivery time is missing. The other training orders took **12, 18, 30 and 84 minutes**. A test order took **150 minutes**. Using the training median, should the missing value be **24** or **30**?

<details>
<summary>Check your answer</summary>

**24 minutes** is the midpoint of 18 and 30. Including the test order shifts the median to 30, letting the test set influence training.

</details>

</details>

[Try the repair demo →](https://nareshkumar17.netlify.app/projects/dataset-doctor)

</td>
</tr>
</table>

## Try a model

| Experiment | What to try |
| --- | --- |
| [**Handwritten digits**](https://github.com/Naresh-Kumar17/svm-handwritten-digits) | [Draw a seven](https://nareshkumar17.netlify.app/projects/svm-handwritten-digits), then add a crossbar. Does the SVM still recognize it at 8 × 8 pixels? |
| [**Karachi air quality**](https://github.com/Naresh-Kumar17/Air_Quality_Forcasating-) | [Replay the PM₂.₅ forecast](https://nareshkumar17.netlify.app/projects/air-quality-forecasting). Switch between 24, 48 and 72 hours and look for the largest miss. |
| [**Road accident severity**](https://github.com/Naresh-Kumar17/Road-Accident-Severity) | [Change the time of day](https://nareshkumar17.netlify.app/projects/road-accident-severity) on a dry road in clear weather. Does the random forest change its prediction? |

<details>
<summary><strong>Reveal the crash model's afternoon and night predictions</strong></summary>

For a two-vehicle crash on a 30 mph urban road, the model's severe injury score rises from **39.5% at 2 PM** to **55.2% at 1 AM** with streetlights. It crosses the 50% threshold, changing the predicted class from slight to severe.

[![The night scenario shows a severe score of 55.2%. Open the interactive comparison.](https://raw.githubusercontent.com/Naresh-Kumar17/portoflio_naresh/main/docs/preview/road.png)](https://nareshkumar17.netlify.app/projects/road-accident-severity)

The model learned from a balanced sample of reported UK injury crashes. These scores describe severity given a crash. [Explore all 64 scenarios](https://github.com/Naresh-Kumar17/portoflio_naresh#crash-severity)

</details>

<details>
<summary><strong>More projects in price analysis, route planning and public services</strong></summary>

- [Discount Check](https://github.com/Naresh-Kumar17/discount-check) compares advertised discounts with price history. [See why the first five listings were inconclusive.](https://github.com/Naresh-Kumar17/discount-check/blob/main/report/report.md)
- [Karachi Smart Route Finder](https://github.com/Naresh-Kumar17/Karachi-Smart-Route-Finder) uses a C++ routing engine and OpenStreetMap data to trace paths across Karachi.
- [Rahbar](https://github.com/Naresh-Kumar17/lastmile-ai-rails) helps people check eligibility for public assistance using voice prompts and offline tools.

</details>

## 3D contribution graph

[**Open the interactive 3D model →**](https://github.com/Naresh-Kumar17/Naresh-Kumar17/blob/main/profile-3d-contrib/contributions.stl) · Drag to rotate, scroll to zoom, or right-drag to pan.

<a href="https://github.com/Naresh-Kumar17/Naresh-Kumar17/blob/main/profile-3d-contrib/contributions.stl">
  <img src="./profile-3d-contrib/profile-night-view.svg" width="100%" alt="My GitHub contribution calendar. Each column represents one day. Open the rotatable model." />
</a>

<p align="center">
  <img src="https://raw.githubusercontent.com/Naresh-Kumar17/Naresh-Kumar17/output/streak.svg" width="495" alt="My current GitHub streak, longest streak and total contributions" />
</p>

<details>
<summary><strong>Watch the snake trace my contributions</strong></summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Naresh-Kumar17/Naresh-Kumar17/output/github-contribution-grid-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/Naresh-Kumar17/Naresh-Kumar17/output/github-contribution-grid-snake.svg" width="100%" alt="Animated snake clearing the squares of my contribution calendar" />
</picture>

</details>

## Tech stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,sklearn,fastapi,ts,react,cpp,postgres,docker,aws,githubactions&amp;theme=dark&amp;perline=10" alt="Python, scikit-learn, FastAPI, TypeScript, React, C++, PostgreSQL, Docker, AWS and GitHub Actions" />
</p>

| What I work on | Tools & methods |
| --- | --- |
| Data analysis & forecasting | Python, pandas, NumPy, SciPy, statsmodels, Matplotlib, Seaborn, Jupyter |
| Machine learning | scikit-learn, imbalanced-learn, decision trees, random forests, support vector machines |
| Voice & AI agents | LiveKit, Deepgram, ElevenLabs, Gemini, LangGraph, MCP |
| Apps & APIs | Streamlit, FastAPI, React, Next.js, TypeScript, Vite, Tailwind CSS |
| Storage & deployment | PostgreSQL, SQLite, Firebase, Docker, GitHub Actions, AWS, Vercel, Netlify |

<details>
<summary><strong>Languages and systems projects</strong></summary>

The [Karachi route planner](https://github.com/Naresh-Kumar17/Karachi-Smart-Route-Finder) pairs C++ graph algorithms with a Python desktop interface. In my [x86 assembly project](https://github.com/Naresh-Kumar17/2048-Game), I worked on tile spawning, scoring and undo.

</details>

---

I’m open to collaborating on **data quality, forecasting and voice AI**. [Email me](mailto:wdnaresh@gmail.com) · [Connect on LinkedIn](https://www.linkedin.com/in/naresh-kumar-ds)

![Profile views](https://komarev.com/ghpvc/?username=Naresh-Kumar17&label=Profile+views&color=3858a8&style=flat-square)
