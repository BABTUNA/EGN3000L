class ActivationHook:
    def __init__(self, layer):
        self.activations = None
        self.gradients = None
        self.forward_handle = layer.register_forward_hook(self._save_activation)
        self.backward_handle = layer.register_full_backward_hook(self._save_gradient)

    def _save_activation(self, module, inputs, output):
        self.activations = output.detach()

    def _save_gradient(self, module, grad_input, grad_output):
        self.gradients = grad_output[0].detach()

    def close(self):
        self.forward_handle.remove()
        self.backward_handle.remove()
