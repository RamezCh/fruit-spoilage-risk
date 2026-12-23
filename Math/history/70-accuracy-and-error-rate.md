# Counting right answers

**The maths behind it:** [Accuracy and error rate](../lessons/70-accuracy-and-error-rate.md)

**A test for a machine.** When Frank Rosenblatt presented his perceptron in 1958, the natural question was: how many patterns does it get right? Accuracy needed no inventor.

**The same exam for all.** Real comparability came with shared data sets. The handwritten digits of MNIST, collected by Yann LeCun and colleagues in the 1990s, became the most famous exam in machine learning. The error fell from about 12 % for a simple linear classifier to below 1 %, and by now the digits are practically solved.

**The big jump.** In 2012 a deep network by Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton reached a top-5 error of 15.3 % in the ImageNet competition. The second-best team had 26.2 %. This one gap changed the direction of the whole field.

**Doubts.** In 2006 David Hand asked in a paper with the title *Classifier technology and the illusion of progress* whether tiny improvements on fixed test sets mean anything in reality. The data of tomorrow differ from those of today by more than the methods differ from each other.

**The limits of the label.** Once models make fewer mistakes than the people who assigned the labels, accuracy measures agreement and no longer truth. Our project has a similar problem: we measure how well a *labelling rule* is recovered.

**Sources**

- Hand, D. J. (2006). Classifier technology and the illusion of progress. *Statistical Science*, 21.
- Krizhevsky, A., Sutskever, I., & Hinton, G. E. (2012). ImageNet classification with deep convolutional neural networks. *NeurIPS*.
- LeCun, Y., et al. (1998). Gradient-based learning applied to document recognition. *Proceedings of the IEEE*, 86.

---

← [Inductive bias](69-inductive-bias.md) · [All lessons](../README.md) · [Decision threshold and costs](71-decision-threshold.md) →
