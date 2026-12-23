# The detour that turned out to be unnecessary

**The maths behind it:** [Weight initialization](../lessons/49-weight-initialization.md)

**The mystery.** Until about 2006 deep networks were considered nearly impossible to train. Two layers worked, five did not. Nobody was quite sure why.

**The detour.** In 2006 Geoffrey Hinton, Simon Osindero and Yee-Whye Teh found a way around it: train the network layer by layer without labels first, then fine-tune the whole. This *pre-training* started the deep learning wave.

**The diagnosis.** In 2010 Xavier Glorot, a PhD student of Yoshua Bengio in Montréal, looked inside. He plotted the size of signals and errors in each layer and saw them shrink. The paper has a modest title: *Understanding the difficulty of training deep feedforward neural networks*. Its solution is one line for the size of the weights. It is known by his first name, *Xavier*, and also as Glorot initialization.

**The factor of two.** Xavier's derivation assumed a nearly linear activation. ReLU silences half of the signals. In 2015 Kaiming He and colleagues at Microsoft Research Asia did the calculation again for ReLU and got an additional factor of 2. With it a network of 30 layers learned, while with the older rule it stood still. In the same paper they reported beating the estimated human error rate on ImageNet.

**The end of the detour.** With good starting values, ReLU and enough data, pre-training was no longer necessary for this purpose. It came back later in another form, as the first training phase of language models.

**Sources**

- Glorot, X., & Bengio, Y. (2010). Understanding the difficulty of training deep feedforward neural networks. *AISTATS*, 249–256.
- He, K., Zhang, X., Ren, S., & Sun, J. (2015). Delving deep into rectifiers. *ICCV*, 1026–1034.
- Hinton, G. E., Osindero, S., & Teh, Y.-W. (2006). A fast learning algorithm for deep belief nets. *Neural Computation*, 18.

---

← [Adam and AdamW](48-adam-and-adamw.md) · [All lessons](../README.md) · [Learning-rate schedules and the cosine](50-cosine-schedule.md) →
