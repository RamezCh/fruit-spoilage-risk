# The most useful tool nobody noticed

**The lesson:** [Automatic differentiation](../lessons/22-automatic-differentiation.md)

**Forwards.** In 1964 Robert Wengert at General Electric published two pages: *A simple automatic derivative evaluation program*. Every arithmetic step also calculates its own slope. It worked, but one run per variable.

**Backwards.** The efficient reverse way was found several times: Seppo Linnainmaa described it in Helsinki in 1970 in his master's thesis, as a method for estimating rounding errors. Bert Speelpenning wrote a program in 1980 that turned any code into code for its derivatives. The field remained small and was hardly known outside engineering and meteorology.

**Two separate worlds.** Researchers in neural networks derived their formulas by hand for decades. A new architecture meant days of algebra and a hunt for sign errors. In 2015 Atılım Güneş Baydin, Barak Pearlmutter and colleagues wrote a survey for the machine learning community that explained to many for the first time that this tool existed.

**The breakthrough.** *Theano* from Montreal (from about 2008) and later *Torch Autograd*, *Chainer* and *TensorFlow* made it an everyday matter. In 2017 **PyTorch** came from Facebook's research lab. It records while the program runs. So one can write ordinary Python with loops and `if`, and still get the slopes.

**The effect.** Trying a new idea no longer costs a week but an hour. Perhaps no other tool accelerated the field so much.

**Sources**

- Baydin, A. G., et al. (2018). Automatic differentiation in machine learning: a survey. *JMLR*, 18.
- Paszke, A., et al. (2019). PyTorch: an imperative style, high-performance deep learning library. *NeurIPS*.
- Wengert, R. E. (1964). A simple automatic derivative evaluation program. *Communications of the ACM*, 7.

---

← [The training loop](21-training-loop.md) · [All lessons](../README.md) · [Tuning the learning rate](23-learning-rate-tuning.md) →
