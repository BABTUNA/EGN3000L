from src.imbalance.counts import inverse_frequency_weights


class SampleDataset:
    targets = [0, 0, 0, 1]
    classes = ["common", "rare"]


def test_rare_class_gets_larger_weight():
    common, rare = inverse_frequency_weights(SampleDataset())
    assert rare > common
