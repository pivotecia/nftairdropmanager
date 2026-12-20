# test_nftairdropmanager.py
"""
Tests for nftairdropmanager module.
"""

import unittest
from nftairdropmanager import nftairdropmanager

class Testnftairdropmanager(unittest.TestCase):
    """Test cases for nftairdropmanager class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = nftairdropmanager()
        self.assertIsInstance(instance, nftairdropmanager)
        
    def test_run_method(self):
        """Test the run method."""
        instance = nftairdropmanager()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
