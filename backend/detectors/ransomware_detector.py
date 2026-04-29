"""
Ransomware Detection Model using PyTorch
Detects ransomware threats based on file behavior and characteristics
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
import numpy as np
from typing import Tuple, Dict
import logging

logger = logging.getLogger(__name__)


class RansomwareDataset(Dataset):
    """Custom Dataset for ransomware detection"""
    
    def __init__(self, features, labels):
        self.features = torch.FloatTensor(features)
        self.labels = torch.LongTensor(labels)
    
    def __len__(self):
        return len(self.features)
    
    def __getitem__(self, idx):
        return self.features[idx], self.labels[idx]


class RansomwareDetector(nn.Module):
    """
    Neural Network for Ransomware Detection
    Features: file size, entropy, api calls, registry changes, network activity
    """
    
    def __init__(self, input_size=20, hidden_size=128):
        super(RansomwareDetector, self).__init__()
        
        self.network = nn.Sequential(
            nn.Linear(input_size, hidden_size),
            nn.BatchNorm1d(hidden_size),
            nn.ReLU(),
            nn.Dropout(0.3),
            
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


class RansomwareDetectionEngine:
    """Engine for training and inference of ransomware detection"""
    
    def __init__(self, device='cpu', lr=0.001, epochs=50):
        self.device = device
        self.lr = lr
        self.epochs = epochs
        self.model = None
        self.optimizer = None
        self.criterion = nn.CrossEntropyLoss()
        
    def train(self, X_train, y_train, batch_size=32):
        """Train ransomware detection model"""
        
        # Initialize model
        self.model = RansomwareDetector(input_size=X_train.shape[1]).to(self.device)
        self.optimizer = optim.Adam(self.model.parameters(), lr=self.lr)
        
        # Create dataset and dataloader
        dataset = RansomwareDataset(X_train, y_train)
        dataloader = DataLoader(dataset, batch_size=batch_size, shuffle=True)
        
        # Training loop
        self.model.train()
        for epoch in range(self.epochs):
            total_loss = 0
            for features, labels in dataloader:
                features = features.to(self.device)
                labels = labels.to(self.device)
                
                self.optimizer.zero_grad()
                outputs = self.model(features)
                loss = self.criterion(outputs, labels)
                loss.backward()
                self.optimizer.step()
                
                total_loss += loss.item()
            
            if (epoch + 1) % 10 == 0:
                logger.info(f"Ransomware Detector - Epoch [{epoch+1}/{self.epochs}], Loss: {total_loss/len(dataloader):.4f}")
    
    def predict(self, X_test):
        """Predict ransomware probability for test samples"""
        self.model.eval()
        
        X_test = torch.FloatTensor(X_test).to(self.device)
        
        with torch.no_grad():
            outputs = self.model(X_test)
            probabilities = torch.softmax(outputs, dim=1)
            predictions = torch.argmax(outputs, dim=1)
        
        return predictions.cpu().numpy(), probabilities.cpu().numpy()
    
    def get_threat_score(self, X_test):
        """Get ransomware threat score (0-1)"""
        _, probabilities = self.predict(X_test)
        # Probability of being malware (class 1)
        return probabilities[:, 1]


def generate_synthetic_ransomware_data(n_samples=1000):
    """Generate synthetic ransomware dataset for testing"""
    
    np.random.seed(42)
    
    # Features: file_size, entropy, api_calls, registry_changes, network_activity, etc.
    n_features = 20
    
    # Benign samples
    benign_features = np.random.normal(loc=[100, 3.5, 5, 2, 1, 0, 0, 0, 0, 0,
                                             10, 5, 2, 1, 0, 0, 0, 0, 0, 0],
                                       scale=[50, 0.5, 3, 1, 0.5, 0.1, 0.1, 0.1, 0.1, 0.1,
                                              5, 2, 1, 0.5, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1],
                                       size=(n_samples // 2, n_features))
    
    # Malware samples
    malware_features = np.random.normal(loc=[500, 7.2, 50, 30, 20, 5, 5, 5, 5, 5,
                                             100, 50, 20, 10, 5, 5, 5, 5, 5, 5],
                                        scale=[100, 0.3, 10, 5, 5, 1, 1, 1, 1, 1,
                                               20, 10, 5, 2, 1, 1, 1, 1, 1, 1],
                                        size=(n_samples // 2, n_features))
    
    X = np.vstack([benign_features, malware_features])
    y = np.hstack([np.zeros(n_samples // 2), np.ones(n_samples // 2)])
    
    # Shuffle
    indices = np.random.permutation(len(X))
    X = X[indices]
    y = y[indices]
    
    return X, y


if __name__ == "__main__":
    # Example usage
    X, y = generate_synthetic_ransomware_data(1000)
    
    # Split data
    split_idx = int(0.8 * len(X))
    X_train, X_test = X[:split_idx], X[split_idx:]
    y_train, y_test = y[:split_idx], y[split_idx:]
    
    # Train model
    engine = RansomwareDetectionEngine(device='cpu', lr=0.001, epochs=50)
    engine.train(X_train, y_train)
    
    # Predict
    predictions, probs = engine.predict(X_test)
    threat_scores = engine.get_threat_score(X_test)
    
    print(f"Accuracy: {np.mean(predictions == y_test):.4f}")
    print(f"Sample threat scores: {threat_scores[:5]}")
