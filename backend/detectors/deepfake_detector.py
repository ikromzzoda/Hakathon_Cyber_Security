"""
Deepfake Detection Model using PyTorch
Detects deepfake videos and images using convolutional neural networks
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
import numpy as np
from torchvision import transforms
from PIL import Image
import logging
from typing import List, Tuple

logger = logging.getLogger(__name__)


class DeepfakeImageDataset(Dataset):
    """Custom Dataset for deepfake detection"""
    
    def __init__(self, images, labels, transform=None):
        self.images = images
        self.labels = torch.LongTensor(labels)
        self.transform = transform
    
    def __len__(self):
        return len(self.images)
    
    def __getitem__(self, idx):
        image = self.images[idx]
        
        if self.transform:
            image = self.transform(image)
        
        return image, self.labels[idx]


class DeepfakeDetectorCNN(nn.Module):
    """
    Convolutional Neural Network for Deepfake Detection
    Analyzes facial features and artifacts
    """
    
    def __init__(self, num_classes=2):
        super(DeepfakeDetectorCNN, self).__init__()
        
        # Convolutional layers
        self.conv_layers = nn.Sequential(
            nn.Conv2d(3, 32, kernel_size=3, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            nn.Dropout(0.3),
            
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            nn.Dropout(0.3),
            
            nn.Conv2d(64, 128, kernel_size=3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            nn.Dropout(0.3),
            
            nn.Conv2d(128, 256, kernel_size=3, padding=1),
            nn.BatchNorm2d(256),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d((1, 1))
        )
        
        # Fully connected layers
        self.fc_layers = nn.Sequential(
            nn.Linear(256, 128),
            nn.ReLU(),
            nn.Dropout(0.4),
            
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Dropout(0.3),
            
            nn.Linear(64, num_classes)
        )
    
    def forward(self, x):
        x = self.conv_layers(x)
        x = x.view(x.size(0), -1)
        x = self.fc_layers(x)
        return x


class DeepfakeDetectionEngine:
    """Engine for training and inference of deepfake detection"""
    
    def __init__(self, device='cpu', lr=0.001, epochs=50, image_size=224):
        self.device = device
        self.lr = lr
        self.epochs = epochs
        self.image_size = image_size
        self.model = None
        self.optimizer = None
        self.criterion = nn.CrossEntropyLoss()
        
        self.transform = transforms.Compose([
            transforms.Resize((image_size, image_size)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406],
                               std=[0.229, 0.224, 0.225])
        ])
    
    def train(self, X_train, y_train, batch_size=32):
        """Train deepfake detection model"""
        
        # Initialize model
        self.model = DeepfakeDetectorCNN().to(self.device)
        self.optimizer = optim.Adam(self.model.parameters(), lr=self.lr)
        
        # Create dataset and dataloader
        dataset = DeepfakeImageDataset(X_train, y_train, transform=self.transform)
        dataloader = DataLoader(dataset, batch_size=batch_size, shuffle=True)
        
        # Training loop
        self.model.train()
        for epoch in range(self.epochs):
            total_loss = 0
            for images, labels in dataloader:
                images = images.to(self.device)
                labels = labels.to(self.device)
                
                self.optimizer.zero_grad()
                outputs = self.model(images)
                loss = self.criterion(outputs, labels)
                loss.backward()
                self.optimizer.step()
                
                total_loss += loss.item()
            
            if (epoch + 1) % 10 == 0:
                logger.info(f"Deepfake Detector - Epoch [{epoch+1}/{self.epochs}], Loss: {total_loss/len(dataloader):.4f}")
    
    def predict(self, X_test):
        """Predict deepfake probability for test images"""
        self.model.eval()
        
        dataset = DeepfakeImageDataset(X_test, np.zeros(len(X_test)), transform=self.transform)
        dataloader = DataLoader(dataset, batch_size=32, shuffle=False)
        
        predictions = []
        probabilities_list = []
        
        with torch.no_grad():
            for images, _ in dataloader:
                images = images.to(self.device)
                outputs = self.model(images)
                probs = torch.softmax(outputs, dim=1)
                pred = torch.argmax(outputs, dim=1)
                
                predictions.extend(pred.cpu().numpy())
                probabilities_list.extend(probs.cpu().numpy())
        
        return np.array(predictions), np.array(probabilities_list)
    
    def get_threat_score(self, X_test):
        """Get deepfake threat score (0-1)"""
        _, probabilities = self.predict(X_test)
        # Probability of being deepfake (class 1)
        return probabilities[:, 1]


def generate_synthetic_deepfake_data(n_samples=200):
    """Generate synthetic deepfake dataset for testing"""
    
    np.random.seed(42)
    
    # Generate random images (simulating real/deepfake)
    real_images = [
        Image.fromarray(np.random.randint(0, 256, (224, 224, 3), dtype=np.uint8))
        for _ in range(n_samples // 2)
    ]
    
    # Deepfake images (with artifacts)
    fake_images = [
        Image.fromarray(np.random.randint(0, 256, (224, 224, 3), dtype=np.uint8))
        for _ in range(n_samples // 2)
    ]
    
    images = real_images + fake_images
    labels = np.hstack([np.zeros(n_samples // 2), np.ones(n_samples // 2)])
    
    return images, labels


if __name__ == "__main__":
    # Example usage
    X, y = generate_synthetic_deepfake_data(200)
    
    # Split data
    split_idx = int(0.8 * len(X))
    X_train, X_test = X[:split_idx], X[split_idx:]
    y_train, y_test = y[:split_idx], y[split_idx:]
    
    # Train model
    engine = DeepfakeDetectionEngine(device='cpu', lr=0.001, epochs=10)
    engine.train(X_train, y_train)
    
    # Predict
    predictions, probs = engine.predict(X_test)
    threat_scores = engine.get_threat_score(X_test)
    
    print(f"Accuracy: {np.mean(predictions == y_test):.4f}")
    print(f"Sample threat scores: {threat_scores[:5]}")
