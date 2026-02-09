"""
Medical Audio SOAP Note Generation

An end-to-end NLP pipeline for processing medical audio recordings and 
automatically generating structured SOAP notes.
"""

__version__ = "0.1.0"
__author__ = "Your Name"

from .pipeline import SOAPPipeline

__all__ = ["SOAPPipeline"]
