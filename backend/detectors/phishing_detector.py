"""
Phishing Detection Model using PyTorch
Detects phishing emails and URLs using text analysis and NLP
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
import logging
from typing import List, Tuple

logger = logging.getLogger(__name__)


class PhishingTextDataset(Dataset):
    """Custom Dataset for phishing text detection"""
    
    def __init__(self, features, labels):
        self.features = torch.FloatTensor(features)
        self.labels = torch.LongTensor(labels)
    
    def __len__(self):
        return len(self.features)
    
    def __getitem__(self, idx):
        return self.features[idx], self.labels[idx]


class PhishingDetector(nn.Module):
    """
    Neural Network for Phishing Detection
    Uses text embeddings as input
    """
    
    def __init__(self, input_size=1000, hidden_size=256):
        super(PhishingDetector, self).__init__()
        
        self.network = nn.Sequential(
            nn.Linear(input_size, hidden_size),
            nn.BatchNorm1d(hidden_size),
            nn.ReLU(),
            nn.Dropout(0.4),
            
            nn.Linear(hidden_size, hidden_size // 2),
            nn.BatchNorm1d(hidden_size // 2),
            nn.ReLU(),
            nn.Dropout(0.3),
            
            nn.Linear(hidden_size // 2, hidden_size // 4),
            nn.BatchNorm1d(hidden_size // 4),
            nn.ReLU(),
            nn.Dropout(0.2),
            
            nn.Linear(hidden_size // 4, 2),  # Binary classification
        )
    
    def forward(self, x):
        return self.network(x)


class PhishingDetectionEngine:
    """Engine for training and inference of phishing detection"""
    
    def __init__(self, device='cpu', lr=0.001, epochs=50):
        self.device = device
        self.lr = lr
        self.epochs = epochs
        self.model = None
        self.optimizer = None
        self.criterion = nn.CrossEntropyLoss()
        self.vectorizer = None
    
    def train(self, texts: List[str], labels: np.ndarray, batch_size=32):
        """Train phishing detection model"""
        
        # Vectorize texts using TF-IDF
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        X_features = self.vectorizer.fit_transform(texts).toarray().astype(np.float32)
        
        # Initialize model
        self.model = PhishingDetector(input_size=X_features.shape[1]).to(self.device)
        self.optimizer = optim.Adam(self.model.parameters(), lr=self.lr)
        
        # Create dataset and dataloader
        dataset = PhishingTextDataset(X_features, labels)
        dataloader = DataLoader(dataset, batch_size=batch_size, shuffle=True)
        
        # Training loop
        self.model.train()
        for epoch in range(self.epochs):
            total_loss = 0
            for features, labels_batch in dataloader:
                features = features.to(self.device)
                labels_batch = labels_batch.to(self.device)
                
                self.optimizer.zero_grad()
                outputs = self.model(features)
                loss = self.criterion(outputs, labels_batch)
                loss.backward()
                self.optimizer.step()
                
                total_loss += loss.item()
            
            if (epoch + 1) % 10 == 0:
                logger.info(f"Phishing Detector - Epoch [{epoch+1}/{self.epochs}], Loss: {total_loss/len(dataloader):.4f}")
    
    def predict(self, texts: List[str]):
        """Predict phishing probability for test texts"""
        self.model.eval()
        
        X_features = self.vectorizer.transform(texts).toarray().astype(np.float32)
        X_test = torch.FloatTensor(X_features).to(self.device)
        
        with torch.no_grad():
            outputs = self.model(X_test)
            probabilities = torch.softmax(outputs, dim=1)
            predictions = torch.argmax(outputs, dim=1)
        
        return predictions.cpu().numpy(), probabilities.cpu().numpy()
    
    def get_threat_score(self, texts: List[str]):
        """Get phishing threat score (0-1)"""
        _, probabilities = self.predict(texts)
        # Probability of being phishing (class 1)
        return probabilities[:, 1]


def generate_synthetic_phishing_data(n_samples=1000):
    """Generate synthetic phishing email dataset"""
    
    np.random.seed(42)
    
    # Legitimate email templates
    legitimate_emails = [
        "Your monthly subscription renewal is confirmed. Thank you for being a valued member.",
        "Welcome to our platform. Your account has been successfully created.",
        "Project update: The new features are ready for deployment next week.",
        "Meeting reminder: Team standup at 10 AM tomorrow in the main conference room.",
        "Your order has been shipped and will arrive within 3-5 business days.",
    ]
    
    # Phishing email templates
    phishing_emails = [
        "URGENT: Verify your account immediately at http://fake-bank-site.com or lose access!",
        "Congratulations! You've won $1,000,000! Click here to claim your prize now!!!",
        "Your account has been compromised. Update your password immediately at verify-now.fake.com",
        "Confirm your identity: We need to verify your personal information, click below",
        "PayPal Alert: Unusual activity detected. Confirm your identity immediately or your account will be closed",
    ]
    
    # Generate dataset
    texts = []
    labels = []
    
    for _ in range(n_samples // 2):
        texts.append(np.random.choice(legitimate_emails))
        labels.append(0)  # Legitimate
        
        texts.append(np.random.choice(phishing_emails))
        labels.append(1)  # Phishing
    
    return texts, np.array(labels)


if __name__ == "__main__":
    # Example usage
    texts, labels = generate_synthetic_phishing_data(1000)
    
    # Split data
    split_idx = int(0.8 * len(texts))
    texts_train, texts_test = texts[:split_idx], texts[split_idx:]
    labels_train, labels_test = labels[:split_idx], labels[split_idx:]
    
    # Train model
    engine = PhishingDetectionEngine(device='cpu', lr=0.001, epochs=50)
    engine.train(texts_train, labels_train)
    
    # Predict
    predictions, probs = engine.predict(texts_test)
    threat_scores = engine.get_threat_score(texts_test)
    
    print(f"Accuracy: {np.mean(predictions == labels_test):.4f}")
    print(f"Sample threat scores: {threat_scores[:5]}")
