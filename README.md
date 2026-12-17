# AI & Data Projects: Divyanshu Samal

[![Tests](https://github.com/samaldivyanshu926-art/divi/actions/workflows/python-app.yml/badge.svg)](https://github.com/samaldivyanshu926-art/divi/actions/workflows/python-app.yml)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

Three working Python apps covering live data pipelines, computer vision and generative AI. Each one runs locally with a single command, works without API keys, and has automated tests.

| Project | What it shows | Stack |
|---|---|---|
| [**India Air Quality Dashboard**](projects/aqi-dashboard/) | Live API → cleaning and validation → interactive dashboard for 8 cities and 6 pollutants, with automatic fallback to sample data | Python, Pandas, Plotly, Streamlit, OpenAQ API |
| [**Smart Waste Classifier**](projects/smart-waste-classifier/) | Six-class image classifier using transfer learning, OpenCV preprocessing and Grad-CAM heatmaps | PyTorch, MobileNetV2, OpenCV, Streamlit |
| [**Text-to-Image AI**](projects/text-to-image-ai/) | Prompt-to-image app with control over guidance, steps, seed and negative prompts; Stability AI → Hugging Face → offline fallback | Stable Diffusion API, Hugging Face, Streamlit |

## Screenshots

**India Air Quality Dashboard**
![India Air Quality Dashboard](docs/screenshots/aqi-dashboard.png)

**Smart Waste Classifier** *(demo weights on a synthetic sample image)*
![Smart Waste Classifier](docs/screenshots/smart-waste-classifier.png)

**Text-to-Image AI** *(interface in offline mode)*
![Text-to-Image AI](docs/screenshots/text-to-image-ai.png)

## Quick start

```bash
git clone https://github.com/samaldivyanshu926-art/divi.git
cd divi/projects/<project-name>
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Each project's README covers API keys, training and data notes. Run `pytest -q` inside a project folder to run its tests.

## Repository layout

```
.
├── projects/
│   ├── aqi-dashboard/            # live air-quality pipeline + dashboard
│   ├── smart-waste-classifier/   # computer vision classifier
│   └── text-to-image-ai/         # generative AI app
├── docs/screenshots/             # images used in these READMEs
└── .github/workflows/            # tests on every push
```

## About

I'm a 2026 B.Tech graduate (Odisha University of Technology & Research) who builds practical tools with Python and AI. Certified in OCI 2025 Generative AI Professional and AI Foundations Associate.

[LinkedIn](https://linkedin.com/in/divyanshu-samal) · [Email](mailto:samaldivyanshu926@gmail.com)

## License

[MIT](LICENSE)
