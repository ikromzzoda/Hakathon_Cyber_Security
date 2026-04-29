"""
Network Anomaly Detection Model using PyTorch Autoencoder
Detects unusual network patterns and suspicious traffic
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
import numpy as np
import logging
from typing import Tuple

logger = logging.getLogger(__name__)


class NetworkDataset(Dataset):
    """Custom Dataset for network traffic data"""
    
    def __init__(self, features, labels=None):
        self.features = torch.FloatTensor(features)
        self.labels = labels if labels is None else torch.FloatTensor(labels)
    
    def __len__(self):
        return len(self.features)
    
    def __getitem__(self, idx):
        if self.labels is not None:
            return self.features[idx], self.labels[idx]
        return self.features[idx], self.features[idx]


class NetworkAutoencoder(nn.Module):
    """
    Autoencoder for Network Anomaly Detection
    Learns normal traffic patterns and detects deviations
    """
    
    def __init__(self, input_size=20):
        super(NetworkAutoencoder, self).__init__()
        
        # Encoder
        self.encoder = nn.Sequential(
            nn.Linear(input_size, 64),
            nn.ReLU(),
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Linear(32, 16),
            nn.ReLU(),
            nn.Linear(16, 8)  # Latent space
        )
        
        # Decoder
        self.decoder = nn.Sequential(
            nn.Linear(8, 16),
            nn.ReLU(),
            nn.Linear(16, 32),
            nn.ReLU(),
            nn.Linear(32, 64),
            nn.ReLU(),
            nn.Linear(64, input_size)
        )
    
    def forward(self, x):
        encoded = self.encoder(x)
        decoded = self.decoder(encoded)
        return decoded, encoded


class NetworkAnomalyDetectionEngine:
    """Engine for training and inference of network anomaly detection"""
    
    def __init__(self, device='cpu', lr=0.001, epochs=50):
        self.device = device
        self.lr = lr
        self.epochs = epochs
        self.model = None
        self.optimizer = None
        self.criterion = nn.MSELoss()
        self.threshold = 0.1
    
    def train(self, X_train, batch_size=32):
        """Train network autoencoder model"""
        
        # Initialize model
        self.model = NetworkAutoencoder(input_size=X_train.shape[1]).to(self.device)
        self.optimizer = optim.Adam(self.model.parameters(), lr=self.lr)
        
        # Create dataset and dataloader
        dataset = NetworkDataset(X_train)
        dataloader = DataLoader(dataset, batch_size=batch_size, shuffle=True)
        
        # Training loop
        self.model.train()
        reconstruction_losses = []
        
        for epoch in range(self.epochs):
            total_loss = 0
            for features, _ in dataloader:
                features = features.to(self.device)
                
                self.optimizer.zero_grad()
                reconstructed, _ = self.model(features)
                loss = self.criterion(reconstructed, features)
                loss.backward()
                self.optimizer.step()
                
                total_loss += loss.item()
            
            avg_loss = total_loss / len(dataloader)
            reconstruction_losses.append(avg_loss)
            
            if (epoch + 1) % 10 == 0:
                logger.info(f"Network Anomaly Detector - Epoch [{epoch+1}/{self.epochs}], Loss: {avg_loss:.4f}")
        
        # Set threshold based on training data
        self._set_threshold(X_train)
    
    def _set_threshold(self, X_train):
        """Calculate anomaly threshold from training data"""
        self.model.eval()
        X_train = torch.FloatTensor(X_train).to(self.device)
        
        with torch.no_grad():
            reconstructed, _ = self.model(X_train)
            reconstruction_errors = torch.mean((X_train - reconstructed) ** 2, dim=1)
        
        # Set threshold at 95th percentile
        self.threshold = torch.quantile(reconstruction_errors, 0.95).item()
    
    def predict(self, X_test):
        """Detect anomalies in test samples"""
        self.model.eval()
        
        X_test = torch.FloatTensor(X_test).to(self.device)
        
        with torch.no_grad():
            reconstructed, _ = self.model(X_test)
            reconstruction_errors = torch.mean((X_test - reconstructed) ** 2, dim=1)
        
        predictions = (reconstruction_errors > self.threshold).cpu().numpy()
        anomaly_scores = reconstruction_errors.cpu().numpy()
        
        return predictions, anomaly_scores
    
    def get_anomaly_score(self, X_test):
        """Get anomaly score (0-1)"""
        _, scores = self.predict(X_test)
        # Normalize scores to [0, 1]
        return scores / (self.threshold * 2)


def generate_synthetic_network_data(n_samples=1000):
    """Generate synthetic network traffic data"""
    
    np.random.seed(42)
    
    # Features: bytes_sent, bytes_received, duration, src_port, dst_port, protocol, flags, etc.
    n_features = 20
    
    # Normal traffic
    normal_traffic = np.random.normal(
        loc=[1000, 1500, 10, 1024, 80, 1, 0, 0, 0, 0,
             100, 50, 20, 5, 0, 0, 0, 0, 0, 0],
        scale=[200, 300, 3, 500, 20, 0, 0, 0, 0, 0,
               50, 20, 10, 2, 0, 0, 0, 0, 0, 0],
        size=(n_samples // 2, n_features)
    )
    
    # Anomalous traffic (DDoS, port scanning, etc.)
    anomalous_traffic = np.random.normal(
        loc=[50000, 100000, 0.1, 5000, 443, 5, 100, 100, 100, 100,
             5000, 1000, 500, 200, 100, 100, 100, 100, 100, 100],
        scale=[10000, 20000, 0.05, 2000, 100, 2, 20, 20, 20, 20,
               1000, 200, 100, 50, 20, 20, 20, 20, 20, 20],
        size=(n_samples // 2, n_features)
    )
    
    X = np.vstack([normal_traffic, anomalous_traffic])
    
    # Shuffle
    indices = np.random.permutation(len(X))
    X = X[indices]
    
    return X


if __name__ == "__main__":
    # Example usage
    X = generate_synthetic_network_data(1000)
    
    # Split data
    split_idx = int(0.8 * len(X))
    X_train, X_test = X[:split_idx], X[split_idx:]
    
    # Train model
    engine = NetworkAnomalyDetectionEngine(device='cpu', lr=0.001, epochs=50)
    engine.train(X_train)
    
    # Detect anomalies
    predictions, scores = engine.predict(X_test)
    
    print(f"Anomalies detected: {np.sum(predictions)}")
    print(f"Sample anomaly scores: {scores[:5]}")
