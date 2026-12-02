# Presentation narration

The main narration takes approximately 3½ minutes. The notebook's final section includes a five-minute sequence of on-screen demonstrations.

### Show the project question

Can one routine photo tell a loading crew which steel coil needs a closer look? That question came from my uncle's company, which helps load steel coils onto ships. Workers photograph each coil during loading. If they spot a dent, a loose strap, or another issue, they also take close-ups. They call a reported issue an *avaria*.

My goal was to predict whether a coil had at least one documented avaria using only its overview photo. I had roughly 3,500 coils, and about 11 percent were positive. I matched photos by coil ID because an overview and its close-up could have different timestamps. Three evidence photos of one coil still counted as one positive coil. A negative label meant no issue was recorded.

### Show the shipment split and four training recipes

To see whether the model could generalize to another shipment, I used MV BBC Naples for validation and held out MV BBC Raise for the final test. I kept all photos of each coil together. On both shipments, the model saw just one routine overview per coil.

I used MobileNetV2, a convolutional neural network pretrained on ImageNet. I trained a new output layer, then fine-tuned the last part of the network on coil photos. Because documented avarias were relatively rare, I gave positive examples more weight during training.

I compared four versions. Model A used overviews resized to 192 pixels per side. Model B replaced some positive overviews with damage close-ups during training. Model C varied the brightness. Model D increased the resolution to 740 pixels per side to preserve smaller details.

### Show the Naples validation table

On Naples, I chose the model that detected the most cases while raising false alarms on at most 10 percent of negative coils. All four raised 26 false alarms. Out of 70 documented cases, A caught six, B caught five, C caught six, and D caught ten. That's why I chose D.

### Show the Raise confusion matrix and precision–recall curve

I then retrained D on the original training data plus Naples, kept the same cutoff, and tested it on Raise. Nineteen of the 280 coils had a documented avaria. The model flagged none. Its accuracy was 93.2 percent, exactly what you'd get by calling every coil negative. Even before applying the cutoff, its scores ranked a damaged coil above a negative one only about half the time.

One limitation comes from the camera angle itself. A close-up can reveal a dent on an edge that the overview barely shows. More pixels can preserve detail only if it's in the frame. Holding out Raise showed why the independent test mattered. Higher resolution helped on Naples, and the final model missed every documented case on a different shipment. Based on that result, I would keep the crew's inspection as the basis for judging cargo condition.
