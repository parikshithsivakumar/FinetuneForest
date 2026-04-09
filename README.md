# Deforestation Twitter Analysis & Community Engagement Platform

A comprehensive Natural Language Processing (NLP) project for analyzing deforestation-related tweets, performing sentiment analysis, and engaging communities through an interactive web platform.

## 🎯 Project Overview

This project combines social media analysis with machine learning to understand public sentiment and discourse around deforestation. It processes Twitter data, applies advanced NLP techniques for emotion detection and topic modeling, and presents insights through an interactive Streamlit-based web application.

## ✨ Key Features

- **Sentiment Analysis**: Uses fine-tuned RoBERTa and DistilBERT models to classify tweet sentiment
- **Emotion Detection**: Identifies specific emotions (positive, negative, neutral) in deforestation-related discourse
- **Topic Modeling**: Automatically extracts dominant topics from tweets
- **Interactive Dashboard**: Streamlit-based web interface for data exploration and visualization
- **Geographic Analysis**: Maps sentiment and engagement across different regions
- **Community Engagement**: Features for sentiment analysis, news feeds, and community chat
- **User Activity Tracking**: Comprehensive analysis of user engagement patterns

## 🛠️ Technology Stack

- **Machine Learning**: Transformers (HuggingFace), PyTorch
- **Data Processing**: Pandas, NumPy
- **NLP Models**: RoBERTa, DistilBERT, SBERT (Sentence-BERT)
- **Web Framework**: Streamlit
- **Visualization**: Plotly, PyDeck
- **Training & Logging**: TensorBoard, Hugging Face Trainer

## 📁 Project Structure

```
.
├── app/                              # Streamlit web application
│   ├── app.py                        # Main application file
│   ├── style.css                     # Custom styling
│   ├── components/                   # UI components
│   └── processed_city_counts.csv     # City-level engagement data
│
├── models/                           # ML model management
│   ├── model_inference.py            # Inference utilities
│   └── saved_models/                 # Pre-trained models
│       ├── roberta_model/            # Fine-tuned RoBERTa
│       ├── roberta_model_final/      # Final RoBERTa version
│       ├── fine_tuned_distilbert/    # DistilBERT model
│       └── fine_tuned_distilbert_final/
│
├── notebooks/                        # Jupyter notebooks for analysis
│   ├── dataset.ipynb                 # Data exploration
│   ├── datavisualization.ipynb       # Visualization analysis
│   ├── model.ipynb                   # Model development
│   ├── Models_final.ipynb            # Final model comparisons
│   ├── Retrained_NewDataset_*.ipynb  # Retraining experiments
│   ├── results/                      # Training checkpoints
│   └── logs/                         # TensorBoard logs
│
├── DatasetMain/                      # Original datasets
│   ├── deforestation_tweets.csv
│   ├── afforestation_tweets.csv
│   └── forest_conservation_tweets.csv
│
├── main.ipynb                        # Main workflow notebook
│
├── *.csv                             # Processed datasets at various stages
│   ├── cleaned_deforestation_tweets.csv
│   ├── deforestation_tweets_with_emotions.csv
│   ├── deforestation_tweets_with_topics.csv
│   ├── deforestation_tweets_with_filled_user_activity.csv
│   └── [other processed versions]
│
└── README.md                         # This file
```

## 📊 Data Pipeline

The project follows a structured data processing pipeline:

1. **Raw Data**: Original tweets from Twitter API (DatasetMain/)
2. **Cleaning**: Text preprocessing and cleaning
3. **Sentiment Analysis**: RoBERTa/DistilBERT sentiment classification
4. **Emotion Detection**: Fine-grained emotion extraction
5. **Topic Modeling**: Dominant topic identification
6. **Feature Engineering**: User activity metrics and temporal features
7. **Final Dataset**: Enriched dataset ready for application

## 🤖 Models

### RoBERTa (Recommended)
- **Use Case**: Primary sentiment analysis model
- **Location**: `models/saved_models/roberta_model_final/`
- **Performance**: Superior zero-shot capabilities
- **Reference**: `models/model_inference.py`

### DistilBERT
- **Use Case**: Lightweight alternative for faster inference
- **Location**: `models/saved_models/fine_tuned_distilbert_final/`
- **Advantage**: Smaller model size, faster predictions

### Sentence-BERT (SBERT)
- **Use Case**: Semantic similarity and clustering
- **Application**: Topic modeling and semantic search

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip or conda
- Git

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd nlp
```

2. **Create and activate virtual environment**
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Running the Application

**Option 1: Streamlit Web App**
```bash
streamlit run app/app.py
```
The app will be available at `http://localhost:8501`

**Option 2: Jupyter Notebooks**
```bash
jupyter notebook
# Then open main.ipynb or notebooks/Models_final.ipynb
```

## 📱 Application Features

### Home Page
- Interactive geographic visualization of tweets
- Regional sentiment distribution
- Platform overview and statistics

### Sentiment Analysis Page
- Real-time text input for sentiment classification
- Confidence scores and emotion breakdown
- Historical sentiment trends

### News Feed
- Curated deforestation-related news
- Community discussions
- Regional engagement metrics

### Community Chat
- Discussion forums
- Peer-to-peer conversations
- Moderated content

### Environmental Challenges
- Active campaigns and initiatives
- User participation tracking
- Impact metrics

## 📈 Model Training

### Training Process
```bash
# Navigate to notebooks directory
cd notebooks

# Open and run the training notebooks
# Primary: Models_final.ipynb
# Alternative: Retrained_NewDataset_Distilbert_Sieberta.ipynb
```

### Key Metrics
- Accuracy, Precision, Recall, F1-Score
- Training/Validation loss curves
- Model checkpoints saved at regular intervals
- TensorBoard logs for visualization

### Training Artifacts
- **Checkpoints**: `notebooks/results/checkpoint-*/`
- **Logs**: `notebooks/logs/` (TensorBoard compatible)
- **Datasets**: `notebooks/train_dataset.pt`, `test_dataset.pt`

## 💾 Data Format

### Input CSV Structure
```csv
text, created_at, user_id, user_name, followers_count, geo, ...
"Deforestation is destroying our planet...", 2024-01-15, 12345, @username, 1000, India, ...
```

### Enriched CSV Structure
```csv
text, created_at, ..., sentiment, emotion, dominant_topic, user_activity_score, ...
"Deforestation is...", 2024-01-15, ..., POSITIVE, hope, environmental_policy, 0.85, ...
```

## 🔄 Data Updates

To process new tweets and update models:

1. Add raw tweets to `DatasetMain/`
2. Run data cleaning and preprocessing in notebooks
3. Apply sentiment/emotion models
4. Store results in appropriate CSV files
5. Restart Streamlit app to reflect changes

## 📝 Configuration

### Model Paths
Update absolute paths in:
- `app/app.py` (line ~10): CSS and model paths
- `models/model_inference.py`: Model weights location

### City Data
Edit city coordinates and engagement metrics in:
- `app/processed_city_counts.csv`

## 🤝 Contributing

1. Create a new branch for features/fixes
2. Update relevant notebooks for analysis
3. Re-train models if data changes significantly
4. Test changes in the Streamlit app
5. Update documentation in notebooks
6. Create a pull request with detailed descriptions

## 📚 Key Notebooks Reference

| Notebook | Purpose |
|----------|---------|
| `dataset.ipynb` | Initial data exploration and statistics |
| `datavisualization.ipynb` | Comprehensive data visualization |
| `model.ipynb` | Model architecture and training |
| `Models_final.ipynb` | Final model comparison and evaluation |
| `Retrained_NewDataset_*.ipynb` | Retraining with new datasets |
| `main.ipynb` | End-to-end workflow |

## 📊 Performance Metrics

The models are evaluated on:
- Sentiment classification accuracy
- Emotion detection precision
- Topic coherence scores
- Inference latency
- GPU memory usage

Latest results available in `notebooks/results/` and visualizable via TensorBoard:
```bash
tensorboard --logdir=notebooks/logs/
```

## 🐛 Troubleshooting

**Model loading errors**: Verify paths in `app/app.py` and `models/model_inference.py`

**Memory issues**: Use DistilBERT model instead of RoBERTa for lighter inference

**Data not updating**: Clear Streamlit cache and restart the app

## 📄 License

[Add your license information here]

## 👥 Authors

[Add author information here]

## 📞 Contact

[Add contact information here]

## 🔗 Resources

- [HuggingFace Transformers Documentation](https://huggingface.co/docs/transformers/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [RoBERTa Paper](https://arxiv.org/abs/1907.11692)
- [DistilBERT Paper](https://arxiv.org/abs/1910.01108)

---

**Last Updated**: April 2024
**Project Status**: Active Development
