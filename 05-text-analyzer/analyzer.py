#!/usr/bin/env python3
"""
PROJECT 5: Text Analyzer & Sentiment Detector
Analyze text, detect sentiment, create word clouds, find patterns

WHAT YOU'LL LEARN:
- Natural Language Processing (NLP)
- Sentiment analysis
- Text preprocessing
- Word frequency analysis
- N-gram detection
- Word cloud generation
- Text statistics
"""

import re
from collections import Counter
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import numpy as np

# =============================================================================
# SAMPLE TEXTS - You can analyze your own!
# =============================================================================

SAMPLE_TEXTS = {
    "product_review": """
    I absolutely love this product! The quality is amazing and it exceeded all my
    expectations. The customer service was fantastic, and delivery was super fast.
    I'm extremely happy with my purchase and would definitely recommend this to
    anyone. Best purchase I've made all year! Five stars!
    """,

    "complaint": """
    This is the worst experience I've ever had. The product broke after just two days.
    Customer service was unhelpful and rude. I'm extremely disappointed and frustrated.
    Complete waste of money. Would not recommend to anyone. Absolutely terrible.
    """,

    "mixed_review": """
    The product itself is decent - good quality materials and nice design. However,
    the shipping took forever (3 weeks!), and when it finally arrived, the packaging
    was damaged. Customer service was okay, they responded but didn't really solve
    my problem. For the price, I expected better. It's usable but not great.
    """,

    "tech_article": """
    Machine learning and artificial intelligence are transforming industries worldwide.
    Deep learning algorithms can now recognize patterns, make predictions, and automate
    complex tasks. Companies are investing billions in AI research and development.
    Natural language processing enables computers to understand human language.
    The future of technology is exciting and rapidly evolving.
    """
}

# =============================================================================
# TEXT PREPROCESSING
# =============================================================================

def clean_text(text):
    """
    Clean and normalize text
    """
    # Convert to lowercase
    text = text.lower()

    # Remove special characters and digits
    text = re.sub(r'[^a-zA-Z\s]', '', text)

    # Remove extra whitespace
    text = ' '.join(text.split())

    return text

def get_words(text):
    """
    Split text into individual words
    """
    clean = clean_text(text)
    words = clean.split()

    # Remove common stop words
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
        'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'been',
        'be', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
        'could', 'should', 'may', 'might', 'can', 'this', 'that', 'these',
        'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they', 'my', 'your'
    }

    # Filter out stop words
    words = [w for w in words if w not in stop_words and len(w) > 2]

    return words

# =============================================================================
# SENTIMENT ANALYSIS
# =============================================================================

# Simple sentiment lexicon (positive and negative words)
POSITIVE_WORDS = {
    'love', 'amazing', 'great', 'excellent', 'fantastic', 'wonderful', 'happy',
    'best', 'good', 'perfect', 'awesome', 'brilliant', 'superb', 'outstanding',
    'recommend', 'beautiful', 'nice', 'quality', 'fast', 'easy', 'helpful'
}

NEGATIVE_WORDS = {
    'hate', 'terrible', 'awful', 'horrible', 'bad', 'worst', 'poor', 'useless',
    'disappointed', 'frustrating', 'broken', 'waste', 'unhelpful', 'rude',
    'slow', 'damaged', 'problem', 'issue', 'complaint', 'difficult'
}

def analyze_sentiment(text):
    """
    Analyze sentiment using simple word matching
    Returns score from -1 (very negative) to +1 (very positive)
    """
    words = set(get_words(text))

    positive_count = len(words & POSITIVE_WORDS)
    negative_count = len(words & NEGATIVE_WORDS)

    total = positive_count + negative_count

    if total == 0:
        return 0.0  # Neutral

    # Calculate sentiment score
    sentiment_score = (positive_count - negative_count) / total

    return sentiment_score

def get_sentiment_label(score):
    """
    Convert numeric score to label
    """
    if score > 0.3:
        return "😊 Positive"
    elif score < -0.3:
        return "😢 Negative"
    else:
        return "😐 Neutral"

# =============================================================================
# TEXT STATISTICS
# =============================================================================

def get_statistics(text, words):
    """
    Calculate various text statistics
    """
    sentences = text.split('.')
    sentences = [s.strip() for s in sentences if s.strip()]

    paragraphs = text.split('\n')
    paragraphs = [p.strip() for p in paragraphs if p.strip()]

    stats = {
        'total_characters': len(text),
        'total_words': len(text.split()),
        'unique_words': len(set(words)),
        'total_sentences': len(sentences),
        'total_paragraphs': len(paragraphs),
        'avg_word_length': np.mean([len(w) for w in words]) if words else 0,
        'avg_sentence_length': len(text.split()) / len(sentences) if sentences else 0
    }

    return stats

# =============================================================================
# WORD FREQUENCY ANALYSIS
# =============================================================================

def get_word_frequency(words, top_n=10):
    """
    Get most common words
    """
    word_counts = Counter(words)
    return word_counts.most_common(top_n)

def get_ngrams(words, n=2):
    """
    Get common n-grams (word pairs, triplets, etc.)
    """
    ngrams = []
    for i in range(len(words) - n + 1):
        ngram = ' '.join(words[i:i+n])
        ngrams.append(ngram)

    ngram_counts = Counter(ngrams)
    return ngram_counts.most_common(5)

# =============================================================================
# VISUALIZATION
# =============================================================================

def create_word_cloud(text, title="Word Cloud"):
    """
    Generate a word cloud visualization
    """
    wordcloud = WordCloud(
        width=800,
        height=400,
        background_color='white',
        colormap='viridis',
        relative_scaling=0.5,
        min_font_size=10
    ).generate(text)

    plt.figure(figsize=(12, 6))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title(title, fontsize=16, fontweight='bold', pad=20)
    plt.tight_layout()

    return plt.gcf()

def create_frequency_chart(word_freq):
    """
    Create bar chart of word frequencies
    """
    words = [item[0] for item in word_freq]
    counts = [item[1] for item in word_freq]

    plt.figure(figsize=(10, 6))
    plt.bar(words, counts, color='steelblue', edgecolor='black')
    plt.title('Top 10 Most Common Words', fontsize=14, fontweight='bold')
    plt.xlabel('Words')
    plt.ylabel('Frequency')
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()

    return plt.gcf()

def create_sentiment_gauge(score):
    """
    Create a visual sentiment gauge
    """
    fig, ax = plt.subplots(figsize=(8, 4))

    # Create a horizontal bar
    ax.barh(0, 1, color='lightgray', height=0.3)

    # Add sentiment marker
    marker_x = (score + 1) / 2  # Convert -1 to 1 → 0 to 1
    color = 'green' if score > 0 else 'red' if score < 0 else 'gray'

    ax.scatter(marker_x, 0, s=500, c=color, zorder=3, edgecolors='black', linewidths=2)

    # Labels
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.5, 0.5)
    ax.set_yticks([])
    ax.set_xticks([0, 0.5, 1])
    ax.set_xticklabels(['Negative', 'Neutral', 'Positive'])

    ax.set_title(f'Sentiment Score: {score:.2f} ({get_sentiment_label(score)})',
                 fontsize=14, fontweight='bold')

    plt.tight_layout()
    return fig

# =============================================================================
# MAIN ANALYSIS FUNCTION
# =============================================================================

def analyze_text(text, name="Text"):
    """
    Complete text analysis
    """
    print("\n" + "=" * 70)
    print(f"ANALYZING: {name}")
    print("=" * 70)

    # Clean and extract words
    words = get_words(text)

    # 1. BASIC STATISTICS
    stats = get_statistics(text, words)

    print("\n📊 TEXT STATISTICS:")
    print(f"   Characters: {stats['total_characters']}")
    print(f"   Words: {stats['total_words']}")
    print(f"   Unique words: {stats['unique_words']}")
    print(f"   Sentences: {stats['total_sentences']}")
    print(f"   Avg word length: {stats['avg_word_length']:.1f} chars")
    print(f"   Avg sentence length: {stats['avg_sentence_length']:.1f} words")

    # 2. SENTIMENT ANALYSIS
    sentiment_score = analyze_sentiment(text)
    sentiment_label = get_sentiment_label(sentiment_score)

    print(f"\n💭 SENTIMENT ANALYSIS:")
    print(f"   Score: {sentiment_score:.2f}")
    print(f"   Classification: {sentiment_label}")

    # Count sentiment words found
    words_set = set(words)
    pos_found = words_set & POSITIVE_WORDS
    neg_found = words_set & NEGATIVE_WORDS

    if pos_found:
        print(f"   Positive words: {', '.join(list(pos_found)[:5])}")
    if neg_found:
        print(f"   Negative words: {', '.join(list(neg_found)[:5])}")

    # 3. WORD FREQUENCY
    word_freq = get_word_frequency(words, top_n=10)

    print(f"\n📝 TOP 10 WORDS:")
    for word, count in word_freq:
        print(f"   {word}: {count}")

    # 4. BIGRAMS (word pairs)
    bigrams = get_ngrams(words, n=2)

    if bigrams:
        print(f"\n🔗 COMMON WORD PAIRS:")
        for bigram, count in bigrams:
            print(f"   '{bigram}': {count}")

    return {
        'stats': stats,
        'sentiment_score': sentiment_score,
        'word_freq': word_freq,
        'words': words,
        'text': text
    }

# =============================================================================
# MAIN PROGRAM
# =============================================================================

def main():
    """
    Main program - analyze sample texts and create visualizations
    """
    print("\n" + "=" * 70)
    print("TEXT ANALYZER & SENTIMENT DETECTOR")
    print("=" * 70)

    # Analyze all sample texts
    results = {}

    for name, text in SAMPLE_TEXTS.items():
        results[name] = analyze_text(text, name.replace('_', ' ').title())

    # Create visualizations
    print("\n" + "=" * 70)
    print("CREATING VISUALIZATIONS")
    print("=" * 70 + "\n")

    # 1. Word clouds for each text
    for name, result in results.items():
        fig = create_word_cloud(result['text'], f"Word Cloud: {name.replace('_', ' ').title()}")
        filename = f"wordcloud_{name}.png"
        fig.savefig(filename, dpi=150, bbox_inches='tight')
        print(f"✅ Saved {filename}")
        plt.close(fig)

    # 2. Sentiment comparison
    plt.figure(figsize=(10, 6))
    names = [n.replace('_', ' ').title() for n in results.keys()]
    scores = [r['sentiment_score'] for r in results.values()]
    colors = ['green' if s > 0 else 'red' if s < 0 else 'gray' for s in scores]

    plt.bar(names, scores, color=colors, edgecolor='black', alpha=0.7)
    plt.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    plt.title('Sentiment Comparison', fontsize=14, fontweight='bold')
    plt.ylabel('Sentiment Score')
    plt.xticks(rotation=15, ha='right')
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    plt.savefig('sentiment_comparison.png', dpi=150, bbox_inches='tight')
    print(f"✅ Saved sentiment_comparison.png")
    plt.close()

    # 3. Word frequency chart (for first text)
    first_result = list(results.values())[0]
    fig = create_frequency_chart(first_result['word_freq'])
    fig.savefig('word_frequency.png', dpi=150, bbox_inches='tight')
    print(f"✅ Saved word_frequency.png")
    plt.close(fig)

    # Summary
    print("\n" + "=" * 70)
    print("✅ ANALYSIS COMPLETE!")
    print("=" * 70)
    print("\nGenerated files:")
    print("  📊 wordcloud_*.png - Word clouds for each text")
    print("  📊 sentiment_comparison.png - Sentiment scores")
    print("  📊 word_frequency.png - Most common words")
    print("\nTry it yourself:")
    print("  1. Edit this script and add your own text to SAMPLE_TEXTS")
    print("  2. Run again to analyze your text!")
    print("\n")

if __name__ == "__main__":
    main()
