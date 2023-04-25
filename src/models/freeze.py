def freeze_backbone(model):
    for parameter in model.parameters():
        parameter.requires_grad = False
    for parameter in model.fc.parameters():
        parameter.requires_grad = True


def unfreeze_last_block(model):
    for parameter in model.layer4.parameters():
        parameter.requires_grad = True
