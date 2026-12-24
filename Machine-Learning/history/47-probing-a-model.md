# The panda that became a gibbon

**The lesson:** [Probing a model](../lessons/47-probing-a-model.md)

**An invisible change.** In 2013 Christian Szegedy and colleagues at Google probed image networks in a new way. They did not turn one knob but all pixels, each by a tiny bit, in exactly the direction that bothers the network most. The picture of a school bus still looked like a school bus to humans. The network said: ostrich. They named it *adversarial examples*.

**The famous panda.** In 2014 Ian Goodfellow, Jonathon Shlens and Christian Szegedy published a picture of a panda. After adding a faint, noise-like pattern the network recognised a gibbon, with a certainty of 99.3 %. Their explanation: the networks are *too linear*. Many tiny changes add up.

**In the real world.** In 2018 researchers around Kevin Eykholt stuck a few black and white strips on a stop sign. A classifier took it for a speed limit in most cases.

**The older tradition.** Asking an unknown system questions is the method of experimental psychology. In 1860 Gustav Fechner in Leipzig founded *psychophysics*: change a stimulus a little and note when a person notices it. Today people probe machines with the same curves with which he examined human beings.

**What remains.** High accuracy on normal pictures does not mean that a model sees the way we do. You only notice by probing.

**Sources**

- Eykholt, K., et al. (2018). Robust physical-world attacks on deep learning visual classification. *CVPR*.
- Goodfellow, I. J., Shlens, J., & Szegedy, C. (2015). Explaining and harnessing adversarial examples. *ICLR*.
- Szegedy, C., et al. (2014). Intriguing properties of neural networks. *ICLR*.

---

← [Explaining a model](46-explaining-models.md) · [All lessons](../README.md) · [Unknown inputs and extrapolation](48-unknown-inputs.md) →
