# The layer with two faces

**The lesson:** [Training mode and evaluation mode](../lessons/26-training-and-evaluation-mode.md)

**A trick that changed everything.** In 2015 Sergey Ioffe and Christian Szegedy at Google introduced *batch normalization*. Every layer normalizes its values with the mean and the spread of the current batch. Networks suddenly trained several times faster and tolerated much larger learning rates.

**The catch.** At prediction time there may be only a single row, without a batch. So one uses averages collected during training. The layer thus has **two behaviours**. If you forget to switch, the prediction for one picture depends on which other pictures happen to be in the same batch. Countless questions in programming forums are due to this one line.

**Right for the wrong reason?** The authors explained the success by calmer inputs of the layers, which they called reduced *internal covariate shift*. In 2018 Shibani Santurkar, Dimitris Tsipras, Andrew Ilyas and Aleksander Mądry deliberately added disturbances that made the inputs restless again. The networks still trained well. According to them the real benefit is a smoother landscape. A good tool, and an explanation that did not hold.

**An alternative.** Language models mostly use *layer normalization* (2016), which only looks at the single example and behaves the same in both modes. One switch less to forget.

**Sources**

- Ba, J. L., Kiros, J. R., & Hinton, G. E. (2016). Layer normalization. arXiv:1607.06450.
- Ioffe, S., & Szegedy, C. (2015). Batch normalization: accelerating deep network training by reducing internal covariate shift. *ICML*.
- Santurkar, S., et al. (2018). How does batch normalization help optimization? *NeurIPS*.

---

← [Network size and capacity](25-network-size.md) · [All lessons](../README.md) · [Trees as readable models](27-trees-as-explanations.md) →
