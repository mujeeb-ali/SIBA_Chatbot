# SIBA AI · Sukkur IBA University chatbot

A student project that answers questions about admissions, fees, scholarships and campus services. It combines local FAQ matching and document retrieval with Google Gemini. Try it in a Streamlit chat window or in a terminal.

## Run locally

The test workflow uses Python 3.10. The dependencies include PyTorch and sentence-transformers, so the initial installation can take time.


```sh
git clone https://github.com/mujeeb-ali/SIBA_Chatbot.git
cd SIBA_Chatbot
```

```sh
python -m venv .venv
```

Activate the environment with `.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` on macOS or Linux. Then install the packages.

```sh
python -m pip install -r requirements.txt
```

For Gemini responses, configure `GEMINI_API_KEY` in your local environment. See [.env.example](.env.example) for the configuration format. Keep real keys out of Git.

| Interface | Run from the project root |
| --- | --- |
| [Web chat](app/streamlit_app.py) | `python -m streamlit run app/streamlit_app.py` |
| [Terminal](code/cli.py) | `python code/cli.py` |
| [Unit tests](tests) | `python -m unittest discover tests -v` |

## Try a question

Ask “Which scholarships are available?” and compare the answer with a more specific follow-up about eligibility. For current fees, deadlines and admission rules, verify the answer with [Sukkur IBA University](https://www.iba-suk.edu.pk/). Some reference documents cover earlier academic years.

## Explore the project

[Reference data](data) · [Setup notes](HOW_TO_RUN.md) · [Retrieval guide](QUICK_SETUP_RAG.md) · [Test workflow](.github/workflows/tests.yml)
