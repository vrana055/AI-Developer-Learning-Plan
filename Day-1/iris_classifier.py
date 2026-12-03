from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("Train accuracy:", accuracy_score(y_train, model.predict(X_train)))
print("Test accuracy: ", accuracy_score(y_test, pred))

ConfusionMatrixDisplay(
    confusion_matrix(y_test, pred), display_labels=load_iris().target_names
).plot()
plt.show()
