# Project 5: Text Analyzer & Sentiment Detector

Analyze text, detect emotions, create word clouds, and find patterns with NLP!

---

## What This Does

This is a **Natural Language Processing (NLP)** project that:

1. **Analyzes text** - Character count, word count, sentence count, etc.
2. **Detects sentiment** - Is the text positive, negative, or neutral?
3. **Finds patterns** - Most common words, word pairs (bigrams)
4. **Creates visualizations** - Word clouds, bar charts, sentiment gauges

**Learn how computers understand human language!**

---

## How to Run

```bash
cd 05-text-analyzer
./run.sh
```

**What happens:**
1. Analyzes 4 sample texts (product reviews, tech article)
2. Prints detailed statistics
3. Detects sentiment for each text
4. Creates beautiful word clouds
5. Saves all visualizations as PNG files

---

## Example Output

### Terminal Output

```
ANALYZING: Product Review
══════════════════════════════════════

📊 TEXT STATISTICS:
   Characters: 245
   Words: 45
   Unique words: 32
   Sentences: 6
   Avg word length: 5.2 chars
   Avg sentence length: 7.5 words

💭 SENTIMENT ANALYSIS:
   Score: 0.85
   Classification: 😊 Positive
   Positive words: love, amazing, fantastic, best, happy
   Negative words: (none found)

📝 TOP 10 WORDS:
   product: 3
   customer: 2
   service: 2
   delivery: 1
   quality: 1
   amazing: 1
   happy: 1
   recommend: 1

🔗 COMMON WORD PAIRS:
   'customer service': 2
   'absolutely love': 1
   'super fast': 1
```

### Visual Output

**1. Word Clouds** - Beautiful visual representation of text
**2. Sentiment Comparison** - Bar chart comparing all texts
**3. Word Frequency** - Top words in a bar chart

---

## What You'll Learn

### NLP Concepts

**1. Text Preprocessing**
```python
# Clean text
text = text.lower()                    # Lowercase
text = re.sub(r'[^a-zA-Z\s]', '', text)  # Remove special chars
words = text.split()                   # Tokenize

# Remove stop words (the, and, is, etc.)
words = [w for w in words if w not in stop_words]
```

**2. Sentiment Analysis**
```python
# Simple lexicon-based approach
positive_words = {'love', 'great', 'amazing'}
negative_words = {'hate', 'terrible', 'awful'}

# Count matches
positive_count = len(words & positive_words)
negative_count = len(words & negative_words)

# Calculate score
sentiment = (positive - negative) / total
```

**3. Word Frequency**
```python
from collections import Counter

word_counts = Counter(words)
top_10 = word_counts.most_common(10)
```

**4. N-grams (word combinations)**
```python
# Bigrams (word pairs)
for i in range(len(words) - 1):
    bigram = f"{words[i]} {words[i+1]}"
```

**5. Word Clouds**
```python
from wordcloud import WordCloud

wordcloud = WordCloud(width=800, height=400)
wordcloud.generate(text)
```

---

## Customization Ideas

### Easy

1. **Analyze Your Own Text**
   - Edit `SAMPLE_TEXTS` dictionary
   - Add your own product reviews, tweets, emails
   - Run to see results!

2. **Add More Sentiment Words**
   - Expand `POSITIVE_WORDS` and `NEGATIVE_WORDS`
   - Makes analysis more accurate

3. **Change Word Cloud Colors**
   - Modify `colormap` parameter
   - Try: 'plasma', 'inferno', 'cool', 'hot'

### Medium

4. **Analyze Files**
   - Read text from a file instead of strings
   - Analyze PDFs, documents, web pages

5. **Compare Multiple Texts**
   - Which author uses more complex words?
   - Which review is more positive?

6. **Emoji Analysis**
   - Count emojis in text
   - Analyze emoji sentiment

### Advanced

7. **Real Sentiment Analysis**
   - Use VADER or TextBlob libraries
   - More accurate than word matching

8. **Topic Modeling**
   - Find main themes in text
   - Group similar documents

9. **Named Entity Recognition**
   - Extract names, places, organizations
   - Identify key entities

---

## Use Cases

**This type of analysis is used for:**

- **Product Review Analysis** - Understand customer sentiment
- **Social Media Monitoring** - Track brand mentions
- **Content Analysis** - Analyze articles, blogs
- **Customer Support** - Detect angry customers
- **Market Research** - Analyze survey responses
- **Email Filtering** - Spam detection
- **Resume Screening** - Extract skills, experience

---

## Libraries Used

| Library | Purpose |
|---------|---------|
| **re** | Regular expressions (text cleaning) |
| **Counter** | Word frequency counting |
| **matplotlib** | Charting and visualization |
| **wordcloud** | Word cloud generation |
| **numpy** | Numerical operations |

---

## Files Generated

```
05-text-analyzer/
├── wordcloud_product_review.png       ← Word clouds
├── wordcloud_complaint.png
├── wordcloud_mixed_review.png
├── wordcloud_tech_article.png
├── sentiment_comparison.png           ← Sentiment bar chart
├── word_frequency.png                 ← Top words chart
├── analyzer.py                        ← Main script
└── run.sh                             ← Run script
```

---

## Experiments to Try

1. **Analyze tweets** - Copy tweets about a topic
2. **Compare authors** - Shakespeare vs modern writer
3. **Product reviews** - Amazon reviews for a product
4. **News articles** - Compare news sources
5. **Your own writing** - Journal entries, essays
6. **Song lyrics** - Analyze your favorite songs
7. **Movie reviews** - Rotten Tomatoes vs IMDb

---

## How Sentiment Analysis Works

```
1. Text Input
   "I love this! Best product ever!"
   ↓
2. Preprocessing
   Remove punctuation, lowercase
   → "i love this best product ever"
   ↓
3. Tokenization
   → ['i', 'love', 'this', 'best', 'product', 'ever']
   ↓
4. Remove Stop Words
   → ['love', 'best', 'product']
   ↓
5. Sentiment Matching
   'love' → positive
   'best' → positive
   ↓
6. Calculate Score
   2 positive, 0 negative
   → Score: +1.0 (very positive!)
```

---

## Real-World NLP

**This project uses simple methods. Production systems use:**

- **Machine Learning** - Trained on millions of texts
- **Deep Learning** - BERT, GPT models
- **Context Understanding** - "This movie is not bad" = positive
- **Sarcasm Detection** - "Oh great, another bug" = negative

**But the core concepts are the same!**

---

## Troubleshooting

**Word cloud not generating?**
- Install wordcloud: `pip install wordcloud`
- May need additional system fonts

**"No module named 'wordcloud'"**
```bash
source venv/bin/activate
pip install wordcloud
```

**Want different sample texts?**
- Edit line 30-60 in `analyzer.py`
- Add your own texts to `SAMPLE_TEXTS`

---

## Resources

**NLP Libraries:**
- [NLTK](https://www.nltk.org/) - Natural Language Toolkit
- [spaCy](https://spacy.io/) - Industrial NLP
- [TextBlob](https://textblob.readthedocs.io/) - Simple NLP
- [VADER](https://github.com/cjhutto/vaderSentiment) - Sentiment analysis

**Learning:**
- [spaCy Course](https://course.spacy.io/) - Free NLP course
- [Real Python NLP](https://realpython.com/nltk-nlp-python/)

---

**You're doing real NLP!** This is how sentiment analysis, content moderation, and text mining work. 🚀

Start with the samples, then analyze your own text!
