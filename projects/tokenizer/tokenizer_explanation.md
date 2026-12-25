### train
This is the main method to begin decomposing text into tokens. First, everything is encoded to utf-8 because it fits into our byte restraint and it ensures every character has a representation we can process. Then, we use byte-pair encoding, which works by comparing the count of each token pair in one pass of all pairs in the text. The winner is then added to our merge dictionary for tracing token ids back to their base token ids. We then add the token to our vocab to make sure we can use the full range of tokens. The new token id is inserted into the string and we repeat until hitting one of our base cases such as the highest pair count being 1 or reach our maximum vocab size.

### encode
Encoding is the process of taking the text and converting it to the token ids found in the merge dictionary. This process is done from left to right in the order of merges because our tokens build upon each other. If a later token was used first it would result in a miss because the definition for the preceding tokens wouldn't exist. Starting with the first 256 bytes ensures the base representation of characters is known for free, which allows our merge dictionary to start at index 256 and beyond. It is expected to be lossless so we can recover full strings later.

### decode
Decoding is the process of taking the token ids and retrieving the corresponding bytes in our vocabulary.
