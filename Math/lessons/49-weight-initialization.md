# 49. Weight initialization

> Start with weights that neither whisper nor shout.

**The story behind it:** [The detour that turned out to be unnecessary](../history/49-weight-initialization.md)

## Intuition

A message is passed along a line of people. If each one speaks a bit more quietly than the last, nothing arrives. If each one speaks a bit louder, the end of the line is screaming. Only if each keeps the volume does the message arrive.

Layers do the same with numbers. A factor of 0.9 per layer looks harmless, yet over 50 layers it leaves 0.5 %. So the starting weights must be sized to keep the volume.

And if all weights are the same, for example zero? Then all neurons in a layer compute the same, get the same blame, and stay the same for ever. A hundred identical neurons are one neuron. Chance is needed to make them different.

![Weight initialization: With starting weights a little too small or too large the signal dies or explodes. If all weights start equal, all neurons stay equal.](../images/49-weight-initialization.png)

*What to see: With starting weights a little too small or too large the signal dies or explodes. If all weights start equal, all neurons stay equal.*

## The maths

For independent weights with mean zero:

$$\mathrm{Var}(z)=n_{\text{in}} \mathrm{Var}(w) E[a^2]$$

ReLU removes the negative half, so $E[a^2]=\frac12\mathrm{Var}(z_{\text{previous}})$. The volume is therefore multiplied by $\frac12n_{\text{in}}\mathrm{Var}(w)$ per layer. Set this to 1:

$$\text{He: }\mathrm{Var}(w)=\frac{2}{n_{\text{in}}},\qquad\text{Xavier: }\mathrm{Var}(w)=\frac{2}{n_{\text{in}}+n_{\text{out}}}$$

Xavier is a compromise between the forward and the backward direction, made for activations that are nearly linear around zero.

## Worked example

Width 32, weights from $N(0,1)$: the factor is $\frac12\cdot32\cdot1=16$ per layer in variance, 4 in size. After 8 layers the signal is $4^8=65536$ times as large.

## In our project

We compared five starts. With 2 layers the three sensible ones are the same. With 8 layers $N(0,1)$ explodes (loss still above 40 after 80 epochs), zeros learn only the class share (0.685), and Xavier and He are ahead of PyTorch's default after 5 epochs (about 0.025 against 0.048). We use He.

## Common trap

Setting the **biases** to zero is fine. Setting the **weights** to zero is not.

## Check yourself

Why does the choice hardly matter for our final network?
<details><summary>Answer</summary>

It has only two hidden layers. A wrong factor needs depth to grow into a problem.
</details>

---

← [Adam and AdamW](48-adam-and-adamw.md) · [All lessons](../README.md) · [Learning-rate schedules and the cosine](50-cosine-schedule.md) →
