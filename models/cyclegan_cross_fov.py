"""
CycleGAN Cross-FOV Transformation for Aurora Images
=====================================================

Implements the CycleGAN-based cross-field-of-view (FOV) transformation
between small-FOV auroral images (containing rare fine-scale structures
such as FAEs) and all-sky images (ASI).

Reference:
  Zhai C Q, Wang Q. Retrieving rare aurora forms from all-sky images
  via synthetic-to-real progressive learning. Adv Polar Sci, 2026.

Based on: Zhu et al. "Unpaired Image-to-Image Translation using
Cycle-Consistent Adversarial Networks" (ICCV 2017)
"""

import torch
import torch.nn as nn
import torch.nn.functional as F


# ============================================================
# Generator: ResNet-based with 9 residual blocks
# ============================================================

class ResidualBlock(nn.Module):
    """Residual block with instance normalization."""

    def __init__(self, channels: int):
        super().__init__()
        self.conv_block = nn.Sequential(
            nn.ReflectionPad2d(1),
            nn.Conv2d(channels, channels, 3),
            nn.InstanceNorm2d(channels),
            nn.ReLU(inplace=True),
            nn.ReflectionPad2d(1),
            nn.Conv2d(channels, channels, 3),
            nn.InstanceNorm2d(channels),
        )

    def forward(self, x):
        return x + self.conv_block(x)


class Generator(nn.Module):
    """
    CycleGAN Generator with 9 residual blocks.

    Input:  256x256 aurora image (small-FOV or ASI)
    Output: 256x256 transformed image (ASI or small-FOV)
    """

    def __init__(self, in_channels=3, out_channels=3, n_residual=9):
        super().__init__()
        # Initial convolution
        self.initial = nn.Sequential(
            nn.ReflectionPad2d(3),
            nn.Conv2d(in_channels, 64, 7),
            nn.InstanceNorm2d(64),
            nn.ReLU(inplace=True),
        )
        # Downsampling (256 -> 64)
        self.down = nn.Sequential(
            self._down_block(64, 128),
            self._down_block(128, 256),
        )
        # Residual blocks
        self.residuals = nn.Sequential(*[ResidualBlock(256) for _ in range(n_residual)])
        # Upsampling (64 -> 256)
        self.up = nn.Sequential(
            self._up_block(256, 128),
            self._up_block(128, 64),
        )
        # Output
        self.output = nn.Sequential(
            nn.ReflectionPad2d(3),
            nn.Conv2d(64, out_channels, 7),
            nn.Tanh(),
        )

    @staticmethod
    def _down_block(in_c, out_c):
        return nn.Sequential(
            nn.Conv2d(in_c, out_c, 3, stride=2, padding=1),
            nn.InstanceNorm2d(out_c),
            nn.ReLU(inplace=True),
        )

    @staticmethod
    def _up_block(in_c, out_c):
        return nn.Sequential(
            nn.ConvTranspose2d(in_c, out_c, 3, stride=2, padding=1, output_padding=1),
            nn.InstanceNorm2d(out_c),
            nn.ReLU(inplace=True),
        )

    def forward(self, x):
        x = self.initial(x)
        x = self.down(x)
        x = self.residuals(x)
        x = self.up(x)
        return self.output(x)


# ============================================================
# Discriminator: 70x70 PatchGAN
# ============================================================

class Discriminator(nn.Module):
    """70x70 PatchGAN discriminator for CycleGAN."""

    def __init__(self, in_channels=3):
        super().__init__()
        self.model = nn.Sequential(
            self._conv(in_channels, 64, normalize=False),
            self._conv(64, 128),
            self._conv(128, 256),
            self._conv(256, 512, stride=1),
            nn.Conv2d(512, 1, 4, padding=1),
        )

    @staticmethod
    def _conv(in_c, out_c, stride=2, normalize=True):
        layers = [nn.Conv2d(in_c, out_c, 4, stride, 1)]
        if normalize:
            layers.append(nn.InstanceNorm2d(out_c))
        layers.append(nn.LeakyReLU(0.2, inplace=True))
        return nn.Sequential(*layers)

    def forward(self, x):
        return self.model(x)


# ============================================================
# CycleGAN Full Model
# ============================================================

class CycleGAN(nn.Module):
    """
    Bidirectional CycleGAN for small-FOV <-> ASI cross-domain translation.

    G_R2A: small-FOV (R) -> ASI (A)
    F_A2R: ASI (A) -> small-FOV (R)

    Losses:
      - Adversarial loss (LSGAN)
      - Cycle consistency loss (L1)
      - Identity loss (optional)
    """

    def __init__(self):
        super().__init__()
        self.G_R2A = Generator()  # small-FOV -> ASI
        self.F_A2R = Generator()  # ASI -> small-FOV
        self.D_R = Discriminator()  # judge small-FOV authenticity
        self.D_A = Discriminator()  # judge ASI authenticity

    def forward(self, real_R, real_A):
        """
        Args:
            real_R: small-FOV images [B, 3, 256, 256]
            real_A: ASI images      [B, 3, 256, 256]
        Returns:
            fake_A: synthesized ASI with FAE morphology
            fake_R: reconstructed small-FOV
            cycle_R, cycle_A: cycle-consistency reconstructions
        """
        fake_A = self.G_R2A(real_R)
        fake_R = self.F_A2R(real_A)
        cycle_R = self.F_A2R(fake_A)
        cycle_A = self.G_R2A(fake_R)
        return fake_A, fake_R, cycle_R, cycle_A

    def synthesize_asi(self, small_fov_image):
        """Synthesize ASI containing rare aurora morphology (inference only)."""
        self.eval()
        with torch.no_grad():
            return self.G_R2A(small_fov_image)


# ============================================================
# Loss Functions
# ============================================================

class GanLoss(nn.Module):
    """LSGAN adversarial loss."""
    def __init__(self):
        super().__init__()
        self.loss = nn.MSELoss()

    def forward(self, pred, target_is_real):
        target = torch.ones_like(pred) if target_is_real else torch.zeros_like(pred)
        return self.loss(pred, target)


class CycleLoss(nn.Module):
    """L1 cycle consistency loss."""
    def forward(self, recovered, real):
        return F.l1_loss(recovered, real)


# ============================================================
# Training Configuration (from paper)
# ============================================================
# - Input: 256x256 (resized from 1024x1024, then random crop)
# - Unpaired: 1,000 small-FOV + 1,000 ASI images
# - Optimizer: Adam (lr=0.0002, beta1=0.5)
# - LR schedule: constant for first 100 epochs, linear decay for next 100
# - Batch size: 1 (instance normalization works best with batch=1)
# - λ_cycle: 10.0 (cycle consistency weight)
# - Data: Antarctic Zhongshan Station, G-band (OI 557.7 nm), 1995-2018
