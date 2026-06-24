# 🚗 Car Price Prediction System

A decoupled, full-stack Machine Learning application designed to predict the market valuation of used vehicles. The system splits the core responsibilities into a predictive **Flask REST API service layer** handling the model inference and data preprocessing, paired with an asynchronous, high-performance **Desktop GUI application layer** built using Python's `tkinter`.

---

## 🌟 Key Features

* **Decoupled Architecture:** Emulates industry-standard production environments by completely separating the Machine Learning backend prediction service from the presentation client.
* **Dynamic Data Loading:** On startup, the desktop interface dynamically interrogates the backend API to pull vehicle manufacturers directly from the trained model's categorical label encoders.
* **Asynchronous Integration & Stability:** Implements explicit network timeouts (`timeout=5`) and delayed initialization loops (`root.after`) to ensure the desktop GUI never blocks or freezes during synchronous socket polling.
* **Polished UX & Validation:** Built using an enhanced Tkinter `clam` theme engine featuring robust type-checking, input form validation, and dedicated visual result containers.

---

## 📐 System Architecture

The client-server communication diagram below illustrates the decoupled structure of this system:

```text
  ┌────────────────────────┐                   ┌────────────────────────┐
  │                        │   HTTP GET / POST │                        │
  │   Desktop GUI Client   │ ────────────────> │   Flask REST API       │
  │   (gui_client.py)      │ <──────────────── │   (app.py)             │
  │                        │   JSON Response   │                        │
  └────────────────────────┘                   └────────────────────────┘
                                                           │
                                                           ▼
                                               ┌────────────────────────┐
                                               │   Trained ML Model     │
                                               │   (Scikit-Learn Pickled)│
                                               └────────────────────────┘