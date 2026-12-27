from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from tensorflow import keras
import numpy as np

iris = load_iris()
X, y = iris.data, iris.target
# scale
X = StandardScaler().fit_transform(X) y = keras.utils.to_categorical(y, 3)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

model = keras.Sequential([
    keras.layers.Dense(16, activation='relu', input_shape=(X.shape[1], )),
    keras.layers.Dense(12, activation='relu'),
    keras.layers.Dense(3, activation='softmax')
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy']) model.fit(X_train, y_train, epochs=50, batch_size=8, verbose=1) loss,
acc = model.evaluate(X_test, y_test, verbose=0)
print("Test accuracy:", acc)
