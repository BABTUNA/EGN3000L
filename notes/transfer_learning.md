# Transfer learning plan

Start with the ResNet18 feature extractor frozen and train only the replacement
classifier. Then unfreeze the last residual block with a smaller learning rate.
Use the ImageNet normalization values expected by the pretrained weights.
