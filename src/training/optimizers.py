from torch.optim import Adam


def classifier_optimizer(model, learning_rate=1e-3):
    parameters = [parameter for parameter in model.parameters() if parameter.requires_grad]
    return Adam(parameters, lr=learning_rate)


def fine_tune_optimizer(model):
    return Adam(
        [
            {"params": model.layer4.parameters(), "lr": 1e-5},
            {"params": model.fc.parameters(), "lr": 1e-4},
        ]
    )
