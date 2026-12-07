# Headphone Detection Using Haar Cascade

Detecting headphones in images using a Haar Cascade Classifier with OpenCV.

I trained a custom Haar Cascade classifier using 170 positive images (containing headphones) and 318 negative images (without headphones). The images were collected and prepared for the training process.

### Training Process

**1. Creating positive samples**

I used `opencv_createsamples` to generate a vector file containing positive training samples. The detection window was set to 24×24 pixels.

```bash
opencv_createsamples -info positives.txt -num 170 -w 24 -h 24 -vec positives.vec
```

**2. Training the classifier**

I used `opencv_traincascade` to train the classifier with Haar features and the Gentle AdaBoost algorithm.

```bash
opencv_traincascade -data classifier -vec positives.vec -bg negatives.txt -numStages 20 -w 24 -h 24 -featureType HAAR -minHitRate 0.995 -maxFalseAlarmRate 0.5
```

The classifier was trained with 20 stages. Each stage learned to distinguish between images containing headphones and background images using Haar-like features.

### Detection

After training, I used the generated `cascade.xml` file to detect headphones in new images with OpenCV. You can also test the classifier using the `test_code.py` file.

### Technologies Used

- Python
- OpenCV
- Haar Cascade

### Project Goal

The goal of this project was to understand traditional object detection techniques, prepare image datasets, train a custom Haar Cascade classifier, and apply it to a real-world object detection task.