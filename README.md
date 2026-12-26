<a href="https://github.com/Naresh-Kumar17/Karachi-Smart-Route-Finder"><img src="./assets/karachi.svg" width="100%" alt="Naresh Kumar, data science in Karachi. My shortest route from Tower to Mazar-e-Quaid is 6.42 km." /></a>

I grew up in **Mithi** and study data science at **FAST–NUCES in Karachi**. I used the street map from our [route finder](https://github.com/Naresh-Kumar17/Karachi-Smart-Route-Finder) to plot a trip from Tower to Mazar-e-Quaid.

<details>
<summary><strong>Close 46 metres of Business Recorder Road.</strong> How much farther would you drive?</summary>

<img src="./assets/detour.svg" width="100%" alt="The dotted route is 6.42 km. Closing one segment near Mazar-e-Quaid sends the red route south along Shahrah-e-Liaquat, adding 440 metres." />

**440 metres farther.** The two routes split just after Tower, even though the closure is near Mazar-e-Quaid. The new route follows Shahrah-e-Liaquat for much of the trip.

I ran [Dijkstra’s algorithm twice](./.github/scripts/profile_maps.py) on the same [street data](https://github.com/Naresh-Kumar17/Karachi-Smart-Route-Finder/blob/main/data/OSM_ATTRIBUTION.md). Both runs follow one-way rules. The second skips one stretch of Business Recorder Road.

</details>

<sub>Map data © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a></sub>

<p align="center">
  <a href="https://nareshkumar17.netlify.app/"><strong>Portfolio</strong></a> ·
  <a href="https://nareshkumar17.netlify.app/resume.pdf">Résumé</a> ·
  <a href="mailto:wdnaresh@gmail.com">Email</a> ·
  <a href="#3d-contribution-graph">3D graph</a>
</p>

<p align="center">
  <a href="https://github.com/Naresh-Kumar17/Voice_Agent"><img src="./assets/telephone.svg" width="49%" alt="Lumora Voice Agent · Open the clinical appointment agent on GitHub" /></a>
  <a href="https://nareshkumar17.netlify.app/projects/dataset-doctor"><img src="./assets/orders.svg" width="49%" alt="Dataset Doctor · Try repairing the missing delivery time on order 1043" /></a>
</p>

**[Lumora Voice Agent](https://github.com/Naresh-Kumar17/Voice_Agent)** handles clinic appointments by phone. I tested what happens when [two callers](https://github.com/Naresh-Kumar17/Voice_Agent/blob/main/evaluation/scenarios/scenario_definitions.py#L150-L180) ask for the same booked 9:30 slot. Only one can switch times.

**[Dataset Doctor](https://github.com/Naresh-Kumar17/Dataset-Doctor)** flags `-999` as a missing delivery time. [Repair order 1043](https://nareshkumar17.netlify.app/projects/dataset-doctor) and see why including the test order changes the answer from 24 to 30 minutes.

## Can you spot the mistake?

My [digit classifier](https://github.com/Naresh-Kumar17/svm-handwritten-digits) read these as **3, 9, 9**. It got one wrong. Which one?

<table>
<tr>
<td width="33%" align="center" valign="top">
<img src="./assets/sample-a.svg" width="100%" alt="Sample A · Open curves on the right. The classifier predicts 3." />
<details>
<summary><strong>Check A</strong></summary>

It’s a **3**. The model got it right.

</details>
</td>
<td width="33%" align="center" valign="top">
<img src="./assets/sample-b.svg" width="100%" alt="Sample B · A thick top stroke and a curved base. The classifier predicts 9." />
<details>
<summary><strong>Check B</strong></summary>

It’s a **5**. The model saw a 9.

</details>
</td>
<td width="33%" align="center" valign="top">
<img src="./assets/sample-c.svg" width="100%" alt="Sample C · A loop with a trailing stroke. The classifier predicts 9." />
<details>
<summary><strong>Check C</strong></summary>

It’s a **9**. The model got it right.

</details>
</td>
</tr>
</table>

[Draw your own digit →](https://nareshkumar17.netlify.app/projects/svm-handwritten-digits) · [Run the notebook](https://colab.research.google.com/github/Naresh-Kumar17/svm-handwritten-digits/blob/main/svm_digits_M0_M11.ipynb) · [See how the SVM votes](https://github.com/Naresh-Kumar17/portoflio_naresh/blob/main/src/data/predictDigit.ts)

## More experiments

- **[Karachi air quality](https://github.com/Naresh-Kumar17/Air_Quality_Forcasating-)** · [Replay the forecast](https://nareshkumar17.netlify.app/projects/air-quality-forecasting) and compare predicted PM₂.₅ with the CAMS reference.
- **[Road accident severity](https://github.com/Naresh-Kumar17/Road-Accident-Severity)** · [Move the same crash from 2 PM to 1 AM](https://nareshkumar17.netlify.app/projects/road-accident-severity) and watch the model’s score change.
- **[Cosmos](https://github.com/Naresh-Kumar17/portoflio_naresh)** · [Explore my portfolio in 3D](https://nareshkumar17.netlify.app/). Each star opens a different project.

<details>
<summary>Discount Check, Rahbar and 2048</summary>

- [Discount Check](https://github.com/Naresh-Kumar17/discount-check) compares advertised discounts with price history. [See why the first five listings were inconclusive.](https://github.com/Naresh-Kumar17/discount-check/blob/main/report/report.md)
- [Rahbar](https://github.com/Naresh-Kumar17/lastmile-ai-rails) helps people check eligibility for public assistance with voice prompts and offline tools.
- [2048 in x86 assembly](https://github.com/Naresh-Kumar17/2048-Game) · I worked on tile spawning, scoring and undo in a team project built with MASM.

</details>

## 3D contribution graph

<a href="https://github.com/Naresh-Kumar17/Naresh-Kumar17/blob/main/profile-3d-contrib/contributions.stl">
  <img src="./profile-3d-contrib/profile-night-view.svg" width="100%" alt="Open the interactive model of my contribution calendar. Each column represents one day." />
</a>

<p align="center">
  <a href="https://github.com/Naresh-Kumar17/Naresh-Kumar17/blob/main/profile-3d-contrib/contributions.stl"><strong>Open the 3D viewer ↗</strong></a> · Drag to rotate and scroll to zoom
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/Naresh-Kumar17/Naresh-Kumar17/output/streak.svg" width="495" alt="My current GitHub streak, longest streak and total contributions" />
</p>

<details>
<summary>Watch the contribution snake</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Naresh-Kumar17/Naresh-Kumar17/output/github-contribution-grid-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/Naresh-Kumar17/Naresh-Kumar17/output/github-contribution-grid-snake.svg" width="100%" alt="Animated snake tracing the squares of my contribution calendar" />
</picture>

</details>

## Tech stack

I use **Python** for modelling, **C++** for graph algorithms and **TypeScript** for interactive demos.

<details>
<summary><strong>Libraries, voice tools and infrastructure</strong></summary>

- **Data and forecasting** · pandas, NumPy, SciPy, statsmodels, Matplotlib, Seaborn and Jupyter
- **Machine learning** · scikit-learn, imbalanced-learn, decision trees, random forests and support vector machines
- **Voice and AI** · LiveKit, Deepgram, ElevenLabs, Gemini, LangGraph and MCP
- **Apps and APIs** · Streamlit, FastAPI, React, Next.js, TypeScript, Vite and Tailwind CSS
- **Storage and deployment** · PostgreSQL, SQLite, Firebase, Docker, GitHub Actions, AWS, Vercel and Netlify

</details>

[Email me](mailto:wdnaresh@gmail.com) · [LinkedIn](https://www.linkedin.com/in/naresh-kumar-ds) · [All repositories](https://github.com/Naresh-Kumar17?tab=repositories)
