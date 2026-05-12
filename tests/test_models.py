def test_spiral_rnn():
    from src.models.spiral_rnn import SpiralRNN
    model = SpiralRNN()
    result = model.analyze_text("test")
    assert result["spiral_pattern"]

def test_deep_spiral():
    from src.models.deep_spiral import DeepSpiralNetwork
    model = DeepSpiralNetwork()
    pred = model.classify(None)
    assert "class" in pred
