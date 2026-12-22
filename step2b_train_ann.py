"""Step 2B (Task 2): Train & Evaluate Keras ANN vs. Logistic Regression for Purchase Prediction."""

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import tensorflow as tf
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, confusion_matrix, f1_score,
    precision_score, recall_score, roc_auc_score,
)
from step2a_pipeline import load_and_clean_data, prepare_ml_data

tf.keras.utils.set_random_seed(42)

def build_ann(input_dim):
    """Build a feedforward ANN for binary purchase-conversion prediction (Week 6)."""
    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(input_dim,)),
        tf.keras.layers.Dense(32, activation="relu"),
        tf.keras.layers.Dropout(0.2),
        tf.keras.layers.Dense(16, activation="relu"),
        tf.keras.layers.Dense(1, activation="sigmoid"),
    ], name="glowstyle_conversion_ann")
    model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    return model

def evaluate_model(name, y_true, y_prob, threshold=0.5):
    """Compute Accuracy, Precision, Recall, F1, ROC-AUC, and confusion matrix."""
    y_pred = (y_prob >= threshold).astype(int)
    res = {
        "Accuracy": accuracy_score(y_true, y_pred),
        "Precision": precision_score(y_true, y_pred),
        "Recall": recall_score(y_true, y_pred),
        "F1": f1_score(y_true, y_pred),
        "ROC-AUC": roc_auc_score(y_true, y_prob),
    }
    print(f"{name:<20} | Acc: {res['Accuracy']:.4f} | Prec: {res['Precision']:.4f} "
          f"| Rec: {res['Recall']:.4f} | F1: {res['F1']:.4f} | AUC: {res['ROC-AUC']:.4f}")
    return res, confusion_matrix(y_true, y_pred)

def save_eval_plots(history, cm_ann, cm_lr):
    """Export ANN learning curves and side-by-side confusion matrices."""
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
    axes[0].plot(history.history["accuracy"], label="Train")
    axes[0].plot(history.history["val_accuracy"], label="Validation")
    axes[0].set(title="ANN Accuracy per Epoch", xlabel="Epoch", ylabel="Accuracy")
    axes[0].legend(); axes[0].grid(alpha=0.25)

    axes[1].plot(history.history["loss"], label="Train")
    axes[1].plot(history.history["val_loss"], label="Validation")
    axes[1].set(title="ANN Binary Cross-Entropy Loss", xlabel="Epoch", ylabel="Loss")
    axes[1].legend(); axes[1].grid(alpha=0.25)
    plt.tight_layout(); plt.savefig("outputs/ann_training_history.png", dpi=150); plt.close()

    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    for ax, cm, title in zip(axes, [cm_ann, cm_lr], ["ANN Confusion Matrix", "Logistic Regression CM"]):
        ax.imshow(cm, cmap="RdPu")
        ax.set(title=title, xticks=[0, 1], yticks=[0, 1],
               xticklabels=["No Buy", "Purchase"], yticklabels=["No Buy", "Purchase"],
               xlabel="Predicted", ylabel="Actual")
        for r in range(2):
            for c in range(2):
                ax.text(c, r, cm[r, c], ha="center", va="center", fontsize=11,
                        color="white" if cm[r, c] > cm.max() / 2 else "black")
    plt.tight_layout(); plt.savefig("outputs/model_comparison_cm.png", dpi=150); plt.close()

if __name__ == "__main__":
    df = load_and_clean_data()
    X_train, X_test, y_train, y_test, scaler, feature_cols = prepare_ml_data(df)

    ann = build_ann(X_train.shape[1])
    early_stop = tf.keras.callbacks.EarlyStopping(
        monitor="val_loss", patience=5, restore_best_weights=True
    )
    history = ann.fit(
        X_train, y_train, epochs=30, batch_size=32,
        validation_split=0.2, callbacks=[early_stop], verbose=0,
    )
    ann_probs = ann.predict(X_test, verbose=0).ravel()

    lr = LogisticRegression(max_iter=1000, random_state=42).fit(X_train, y_train)
    lr_probs = lr.predict_proba(X_test)[:, 1]

    print("\n=== TEST SET EVALUATION (ANN vs. LOGISTIC REGRESSION) ===")
    _, cm_ann = evaluate_model("ANN (Keras)", y_test, ann_probs)
    _, cm_lr = evaluate_model("Logistic Regression", y_test, lr_probs)

    save_eval_plots(history, cm_ann, cm_lr)
    ann.save("outputs/ann_conversion_model.keras")
    joblib.dump({"scaler": scaler, "feature_cols": feature_cols}, "outputs/preprocess_artifacts.joblib")
    print(f"\nStopped at epoch {len(history.history['loss'])} | Saved model, artifacts, and plots to outputs/.")
