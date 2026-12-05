"""Optional PyTorch tabular anomaly autoencoder."""
import torch
from torch import nn
class TransactionAutoencoder(nn.Module):
    def __init__(self,n_features):
        super().__init__(); self.encoder=nn.Sequential(nn.Linear(n_features,32),nn.ReLU(),nn.Linear(32,8)); self.decoder=nn.Sequential(nn.Linear(8,32),nn.ReLU(),nn.Linear(32,n_features))
    def forward(self,x): return self.decoder(self.encoder(x))
