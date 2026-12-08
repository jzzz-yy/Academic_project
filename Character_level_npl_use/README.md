# Character-Level Shakespeare Text Generator

A deep learning NLP project that learns the stylistic patterns, vocabulary, and rhythm of William Shakespeare—one character at a time. Trained on *Hamlet*, *Macbeth*, and *Julius Caesar*, this stacked LSTM model generates original Shakespearean prose from any starting prompt.

## How It Works
* **Dataset:** Combined raw text from three classic tragedies via the NLTK Gutenberg corpus.
* **Architecture:** Character embedding layer followed by two stacked 256-unit LSTM layers with Dropout (0.2) regularization.
* **Training:** Optimized with Adam, dynamic learning rate scheduling (`ReduceLROnPlateau`), and `SparseCategoricalCrossentropy(from_logits=True)` over 30 epochs.
* **Controllable Creativity:** Uses temperature-scaled categorical sampling to balance coherent English structure (`temp = 0.5`) against creative, unpredictable phrasing (`temp = 0.8+`).

## Sample Output
**Prompt:** `"to be, or not to be, that is the questio"` *(Temperature: 0.5)*
> to be, or not to be, that is the question  
> of hamlet, so struth haue do in the postard,  
> of day whom they know the spirit, and still,  
> and the tor-men of this hands, this is the deed:  
> i haue a strange dauinions for the reuerts

## Quickstart
1. Clone the repository:
   ```bash
   git clone [https://github.com/jzzz-yy/Academic_project/blob/main/Character_level_npl_use/character_level_NLP.ipynb](https://github.com/jzzz-yy/Academic_project/blob/main/Character_level_npl_use/character_level_NLP.ipynb)
   cd character_level_NLP
