# 41. Neurons, layers and the MLP

> Many simple judges, stacked so that later ones judge the opinions of earlier ones.

**The story behind it:** [The runaway, the machine that would walk, and the long winter](../history/41-neurons-and-layers.md)

## Intuition

One neuron is a small judge: it weighs its inputs, adds them up and speaks only if the total is high enough. Alone it can draw one straight cut.

Now let several judges look at the same case, and let another judge listen to *them*. The first might say "it is bright", the second "it is an orange". The next one combines: "bright **and** orange: Bad". Stacking simple decisions gives complicated ones. The picture shows how more hidden neurons bend the border step by step until it fits.

![Neurons, layers and the MLP: One hidden neuron cannot enclose the dark dots. Three make a polygon, and 24 come close to a circle.](../images/41-neurons-and-layers.png)

*What to see: One hidden neuron cannot enclose the dark dots. Three make a polygon, and 24 come close to a circle.*

## The maths

$$\mathbf a^{(\ell)}=h\left(W^{(\ell)}\mathbf a^{(\ell-1)}+\mathbf b^{(\ell)}\right),\qquad \mathbf a^{(0)}=\mathbf x,\qquad p=\sigma(z)$$

**Why the bend $h$ is necessary.** Without it, two layers collapse into one: $W_2(W_1\mathbf x)=(W_2W_1)\mathbf x$. A hundred layers would still be a straight cut.

**Universal approximation.** With one hidden layer and enough neurons a network can approximate any continuous function on a bounded region as closely as you like. The theorem says that good weights *exist*. It does not say that training finds them.

## Worked example

Our network has 8 inputs, two hidden layers of 64 and one output:

$$(8\cdot64+64)+(64\cdot64+64)+(64+1)=576+4160+65=4801$$

parameters.

## In our project

MLP means *multi-layer perceptron*. The 64-64 network was the best of 24 random configurations and reaches 99.3 % on the large test. Its hidden layers learn the combinations of fruit and sensor values that logistic regression cannot express.

## Common trap

"Neuron" is a metaphor. Real nerve cells fire in pulses over time and are far more complicated.

## Check yourself

How many parameters does a layer with 10 inputs and 5 neurons have?
<details><summary>Answer</summary>

$10\cdot5+5=55$: one weight per connection plus one bias per neuron.
</details>

---

← [Baselines and the class share](40-baselines-and-class-share.md) · [All lessons](../README.md) · [The ReLU activation](42-relu.md) →
