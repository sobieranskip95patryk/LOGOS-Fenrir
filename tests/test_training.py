def test_spiral_trainer():
    from src.models.spiral_rnn import SpiralRNN
    from src.training.spiral_trainer import SpiralTrainer
    model = SpiralRNN()
    trainer = SpiralTrainer(model)
    assert trainer.train([], epochs=1)
