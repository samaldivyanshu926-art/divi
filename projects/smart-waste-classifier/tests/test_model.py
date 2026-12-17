from pathlib import Path

import torch

from src.model import CLASS_NAMES, build_model, load_model
from src.predict import predict_image
from src.preprocess import load_image, preprocess_for_model

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "sample_images" / "plastic_1.png"


def test_model_outputs_one_score_per_class():
    model = build_model(pretrained=False).eval()
    with torch.no_grad():
        logits = model(torch.zeros(1, 3, 224, 224))
    assert logits.shape == (1, len(CLASS_NAMES))


def test_preprocess_produces_model_ready_tensor():
    tensor = preprocess_for_model(load_image(SAMPLE))
    assert tuple(tensor.shape) == (1, 3, 224, 224)


def test_bundled_demo_weights_predict_a_valid_class():
    model = load_model(device="cpu")
    with torch.no_grad():
        result = predict_image(SAMPLE, model=model)
    assert result["class"] in CLASS_NAMES
    assert abs(sum(result["probabilities"].values()) - 1.0) < 1e-4
