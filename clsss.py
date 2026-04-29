from tensorflow import keras
import numpy as np

class Classifier:
    def __init__(self, model, label_path):
        """
        Initialize with a loaded Keras model and label file path.

        Parameters:
        - model: a loaded tf.keras Model object (from SavedModel dir or .h5)
        - label_path: path to label text file
        """
        self.model = model  # Model passed directly (Loaded outside)
        
        with open(label_path, "r") as f:
            self.labels = [line.strip() for line in f.readlines()]
    
    def getPrediction(self, img, draw=True):
        """
        Predict label for given preprocessed image.

        Args:
        - img: numpy image array
        - draw: optional flag, unused here

        Returns:
        - prediction: label string
        - index: predicted label index
        """
        # Resize to (224, 224) - adjust size depending on your model input
        img = keras.preprocessing.image.smart_resize(img, (224, 224))
        img = img.astype('float32') / 255.0
        img = img.reshape(1, *img.shape)  # Add batch dimension
        
        preds = self.model.predict(img)
        index = preds.argmax()
        prediction = self.labels[index]
        
        return prediction, index