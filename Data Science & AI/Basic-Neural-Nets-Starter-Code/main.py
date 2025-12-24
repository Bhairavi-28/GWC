import pandas as pd
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import confusion_matrix, accuracy_score
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

# Load the training dataset
train_data = pd.read_csv('fashion_mnist_20bal_train.csv')
test_data = pd.read_csv('fashion_mnist_20bal_test.csv')  # Assuming a separate test dataset is provided

# Separate the data (features) and the classes
X = train_data.drop('class', axis=1) / 255.0  # Features
y = train_data['class']  # Target

# Split the data into training and validation sets
X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

# Load the test dataset
X_test = test_data.drop('class', axis=1) / 255.0
y_test = test_data['class']

# Create and train the neural network model
neural_net_model = MLPClassifier(hidden_layer_sizes=(32,), random_state=42, tol=0.005, max_iter=500)
neural_net_model.fit(X_train, y_train)

# Predict the classes
y_pred_train = neural_net_model.predict(X_train)
y_pred_val = neural_net_model.predict(X_val)
y_pred_test = neural_net_model.predict(X_test)

# Calculate performance results
train_accuracy = accuracy_score(y_train, y_pred_train)
validation_accuracy = accuracy_score(y_val, y_pred_val)
test_accuracy = accuracy_score(y_test, y_pred_test)

# Generate and display the confusion matrix for test data
conf_matrix = confusion_matrix(y_test, y_pred_test)
class_ids = sorted(set(y_test))

# Print confusion matrix
print(f"Test Size: {len(y_test)}")
print("Confusion Matrix:")
print(f"{'':9s}", end='')
for label in class_ids:
    print(f"Class {label:2d} ", end='')
print()

for i, row in enumerate(conf_matrix):
    print(f"Class {class_ids[i]}:", " ".join(f"{num:8d}" for num in row))

# Analyze which classes were most often misidentified
misidentified_counts = conf_matrix.sum(axis=1) - conf_matrix.diagonal()
most_misidentified_classes = misidentified_counts.argsort()[-3:][::-1]

print("\nMost often misidentified classes and their most common misidentifications:")
for class_idx in most_misidentified_classes:
    class_id = class_ids[class_idx]
    misidentified_as = conf_matrix[class_idx].argmax()
    print(f"Class {class_id} was most often misidentified as Class {misidentified_as}")

# Display Overall Training, Validation, and Test Accuracy
print(f"\nOverall Training Accuracy: {train_accuracy:.2%}")
print(f"Overall Validation Accuracy: {validation_accuracy:.2%}")
print(f"Overall Test Accuracy: {test_accuracy:.2%}")

# Optional: Visualize some of the test images
row_number = 5  # Change this value to see different items
image_data = X_test.iloc[row_number].values.reshape(28, 28)
plt.imshow(image_data, cmap='gray')
plt.title(f"Image at row {row_number}")
plt.show()

class_number = 3  # Example: Change this value to see different classes
class_images = X_test[y_test == class_number].values
for i in range(min(5, len(class_images))):  # Display first 5 images of the class
    plt.imshow(class_images[i].reshape(28, 28), cmap='gray')
    plt.title(f"Class {class_number} - Image {i+1}")
    plt.show()




