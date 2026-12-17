### Data
Typically, this is the input that is used to train the model typically scraped from general internet. In the initial talk, 10tb is cited, but this will vary depending on desired model capability. In addition, there is deduping and quality control happening to some extent here.

### Tokenizer
The talk doesn't cover this much (or at all?). At this point, I would describe it as a unit of information for the neural network. It can range from a single character to many characters depending on the goal.

### Pretraining
This is the initial training that gives us a basic LLM that can generate documents by predicting the next token. It is trained on a massive dataset across many subjects, but due to this being a "lossy compression" you can get themes, but not ver batim information.

### Fine-tuning | RLHF
This takes a model and teaches it the capability to be an "assistant". The video cites this as a question and answer style model, but this can be generalized to the specialization step to suit the model to the needs. This is done by a combo of Human and machine interaction, where labels are determined and specific high quality data is used. The speaker cites this being about alignment for you goal.

### Inference
This is when a model is prompted and begins executing to answer a query. This is done by predicting a token and iterating until a satisfactory answer is reached.

### Serving
