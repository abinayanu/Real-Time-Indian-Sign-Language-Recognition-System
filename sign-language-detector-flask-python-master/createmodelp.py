import os
import cv2
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier  # or any ML model
from tqdm import tqdm

# Path to the dataset
data_dir = "Data"
categories = sorted(os.listdir(data_dir))  # ['0', '1', ..., '32']

data = []
labels = []
"""
# Load and preprocess images
for category in tqdm(categories):
    category_path = os.path.join(data_dir, category)
    label = int(category)
    
    for img_file in os.listdir(category_path):
        img_path = os.path.join(category_path, img_file)
        try:
            img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)  # Read in grayscale
            img = cv2.resize(img, (64, 64))  # Resize to fixed size
            data.append(img.flatten())  # Flatten image to 1D vector
            labels.append(label)
        except Exception as e:
            print(f"Error reading {img_path}: {e}")
"""

import cv2
import mediapipe as mp
import os
import numpy as np
import pickle
from tqdm import tqdm

mp_hands = mp.solutions.hands

data = []
labels = []

DATA_DIR = "Data"  # same folder with 0..32 subfolders

for label in os.listdir(DATA_DIR):
    label_dir = os.path.join(DATA_DIR, label)
    for img_file in tqdm(os.listdir(label_dir)):
        img_path = os.path.join(label_dir, img_file)
        img = cv2.imread(img_path)
        if img is None:
            continue
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        with mp_hands.Hands(static_image_mode=True, max_num_hands=1, min_detection_confidence=0.3) as hands:
            results = hands.process(img_rgb)
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    data_aux = []
                    x_ = []
                    y_ = []
                    for lm in hand_landmarks.landmark:
                        x_.append(lm.x)
                        y_.append(lm.y)
                    for lm in hand_landmarks.landmark:
                        data_aux.append(lm.x - min(x_))
                        data_aux.append(lm.y - min(y_))

                    if len(data_aux) == 42:  # 21 landmarks * 2
                        data.append(data_aux)
                        labels.append(int(label))
                        
# Convert to NumPy arrays
X = np.array(data)
y = np.array(labels)
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

X = np.array(data)
y = np.array(labels)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save model
with open("model.p", "wb") as f:
    pickle.dump({'model': model}, f)

print("✅ Landmark-based model trained and saved as model.p")

"""
# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model (you can change classifier)
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# Save model
model_dict = {'model': model}
with open("model.p", "wb") as f:
    pickle.dump(model_dict, f)

print("✅ Model trained and saved as model.p")
"""