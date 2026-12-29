<!-- Final project for the Building AI course, created by Reaktor Innovations and University of Helsinki. -->

# Animal Image Classifier with AI

Final project for the Building AI course

## Summary

An AI-powered Python application that automatically identifies and classifies animals from images using a pre-trained Vision Transformer (ViT) model. Users can simply provide a local image file or a URL to get the top three predicted animal species along with their confidence scores.

## Background

Identifying animal species accurately from photographs can be challenging for non-experts, students, or wildlife enthusiasts. Manual identification often requires searching through field guides or websites, which can be time-consuming.

Key problems this project aims to address:
- **Difficulty in quick species identification:** Many people encounter unfamiliar animals in daily life, nature, or online and want instant, reliable information.
- **High barrier to building AI solutions:** Training an image classification model from scratch requires massive datasets and heavy computing power. This project demonstrates how pre-trained models make AI accessible and practical.
- **Educational need:** Students and beginners learning AI need simple, working examples of computer vision to understand how modern image recognition operates.

My motivation for this project is to combine an interest in wildlife with practical AI tools, turning complex deep learning models into an easy-to-use script.

## How is it used?

The solution is designed to be lightweight and easy to run directly from the command line. It can be used by students, educators, hobbyists, or anyone curious about identifying an animal in a photo.

### Prerequisites & Installation
Install the required Python libraries using pip:
```bash
pip install "transformers[torch]" pillow

### Running Code
Install the required Python libraries using pip:
```bash
script: python classify_animal.py
