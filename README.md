<!-- neofetch.svg is generated: edit neofetch.py, then run `python3 neofetch.py` -->
<img src="./neofetch.svg" width="100%" alt="neofetch: Rajath A · B.E. CSE @ DSCE · ML intern at IISc (TANUH) · app dev intern at Studio ILIOS · Python, TypeScript, PyTorch, React Native, Next.js" />

CS undergrad in Bangalore who builds across the stack: **medical-imaging ML at IISc**, a **health and fitness app** at a startup, and an **Android app that runs an LLM fully on-device**. I like owning a project end to end, from the data model to the last pixel of the theme.

### `$ cat now.md`

- **IISc (TANUH)**, ML intern: training and evaluating deep-learning models that estimate clinical biomarkers straight from medical images. Lately that means fusing image features with patient metadata, and building a reproducible evaluation layer (multi-seed cross-validation, ensembling, calibration, subgroup error analysis).
- **Studio ILIOS**, app dev intern: building a health and fitness app in React Native with a Node/Express backend, from sign-in and payments to the features people use every day.
- **Weekends**: shipping new releases of [kosh](https://github.com/rajath-2/kosh).

### `$ ls ~/built`

**[kosh](https://github.com/rajath-2/kosh)**: bank SMS in, expense ledger out, all on the phone<br>
Android budget tracker that turns bank SMS and UPI notifications into a categorised ledger. **No backend, no account**: your money data never leaves the device. MIT, 4 releases.
- Regex parsers for known banks; **Gemma 3 1B runs on-device** for formats it hasn't seen, and learns each sender's message shape
- Spots duplicates across SMS and notifications, and transfers between your own accounts
- Receipt bill-splitting with on-device OCR, budgets with overspend alerts, biometric lock
- Backups encrypted with scrypt + XChaCha20-Poly1305

<sub>`React Native` `Expo` `TypeScript` `WatermelonDB` `llama.rn`</sub>

**[DevMatrix](https://github.com/Script-GH/DevMatrix)**: **1st place**, college hackathon<br>
Stops "works on my machine" before it starts.
- A CLI checks your environment against the project's declared dependencies and catches version mismatches before runtime
- Any dependency change syncs to the whole team in real time through a shared dashboard
- An **LLM agent (Llama 3 on Groq)** generates and runs the shell commands to fix what it finds

<sub>`Next.js` `Supabase` `Groq` `CLI` `VS Code extension`</sub>

**[PlantCare AI](https://github.com/rajath-2/PlantCare-AI)**: plant-disease diagnosis from a photo ([live](https://plant-care-ai-theta.vercel.app))<br>
Upload a photo of a leaf and get a **diagnosis and a 7-day care plan** for it.
- Keeps a record of each plant's health and care history
- A marketplace where farmers list fresh produce and buyers order it directly

<sub>`Next.js` `TypeScript` `FastAPI` `MongoDB`</sub>

**[DSCE Alumni Connect](https://github.com/AnshulBytes112/DsceAlumniConnect)**: connecting DSCE students with alumni<br>
Installable PWA for mentorship and event discovery, on phones and desktops.
- I built the **auth and role-based access layer** and the Supabase APIs for profiles and events
- Made the frontend **work offline** with service workers

<sub>`React` `Supabase` `PWA`</sub>

### `$ ls ~/.config`

**[charcoal-gnome](https://github.com/rajath-2/charcoal-gnome)**: GNOME 51 themes, an adaptive floating top bar, icons and cursors, plus an offline installer with backups<br>
**[Ocean-Of-Blues](https://github.com/rajath-2/Ocean-Of-Blues)**: custom CSS theme for Zen browser, 7 stars

### `$ cat stack.txt`

| | |
|---|---|
| **Languages** | Python, TypeScript, JavaScript, Java, C, C++, SQL |
| **ML** | PyTorch, Keras, CNNs, transfer learning (ResNet, VGG), multimodal fusion, calibration, Grad-CAM, scikit-learn, pandas |
| **LLMs** | on-device (llama.rn, Gemma), LangGraph, Groq, RAG pipelines |
| **Mobile & web** | React Native, Expo, React, Next.js, Node, Express, FastAPI, PWAs |
| **Data** | Supabase (Postgres), MongoDB, WatermelonDB |
| **Tools** | Git, Linux, Bash, Vercel, Android ADB |

### `$ ./reach-me.sh`

[LinkedIn](https://www.linkedin.com/in/rajath25/) · [rajath25.a@gmail.com](mailto:rajath25.a@gmail.com) · Bangalore, India
