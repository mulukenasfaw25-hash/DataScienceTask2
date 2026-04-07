📊 Statistical Engineering & Simulation Project

🚀 Project Overview

This project implements a **pure Python statistical engine** and a **Monte Carlo

 simulation** to demonstrate key statistical concepts.

Part 1: Statistical Engine

A custom-built `StatEngine` class processes raw 1D numerical data and computes:

- Mean, Median, Mode

- Variance (Sample & Population)

- Standard Deviation

- Outlier Detection (Z-score method)

All calculations are implemented **from scratch without external libraries** to ensure 

deep understanding of statistical logic.

 Part 2: Probability Simulation

A Monte Carlo simulation models a **server crash system** with a theoretical probability

 of **4.5% (0.045)**.

The simulation demonstrates the **Law of Large Numbers (LLN)**:

> As the number of trials increases, the simulated probability approaches the true 

probability.

 🧠 Mathematical Logic

📌 Mean

\[

\text{Mean} = \frac{\sum x}{n}

\]

📌 Median

- Data is first sorted.

- If **odd number of elements**:

  - Middle value is selected.

- If **even number of elements**:

\[

\text{Median} = \frac{x_{n/2} + x_{(n/2)-1}}{2}

\]

📌 Variance

Variance measures how far data points are from the mean.

Population Variance:

\[

\sigma^2 = \frac{\sum (x - \mu)^2}{n}

\]

 Sample Variance (Bessel’s Correction):

\[

s^2 = \frac{\sum (x - \bar{x})^2}{n - 1}

\]

📌 Standard Deviation

\[

\text{Standard Deviation} = \sqrt{\text{Variance}}

\]

📌 Outlier Detection (Z-score)

\[

z = \frac{|x - \text{mean}|}{\text{standard deviation}}

\]

- Values with **z > threshold (default = 2)** are considered outliers.

⚙️ Setup Instructions

 1. Clone the repository
```bash
git clone https://github.com/your-username/statistical_engine.git
cd statistical_engine
2. Run the program
python main.py
3. Provide input when prompted

Example:

Enter numbers separated by space: 10 20 20 30 100
🧪 Testing

This project uses Python’s built-in unittest framework.

Run tests:

python -m unittest

Tests include:

Mean and median correctness (even & odd cases)

Error handling (empty list)

Standard deviation accuracy

✅ Acceptance Criteria Checklist

✔ Core Functionality

 Calculates Mean correctly

 Calculates Median (even & odd cases)

 Calculates Mode (supports multimodal)

 Returns message when no mode exists

✔ Dispersion Logic

 Correct Population Variance implementation

 Correct Sample Variance (Bessel’s correction)

 Standard Deviation derived correctly

✔ Outlier Detection

 Uses Z-score method

 Supports adjustable threshold

 Returns correct outliers

✔ Error Handling

 Handles empty dataset (no crash)

 Detects invalid data types

 Prevents division errors

✔ Probability Simulation (Part 2)

 Simulates 4.5% crash probability

 Uses random module correctly

 Demonstrates Law of Large Numbers

 Shows convergence with large samples

📌 Conclusion

This project demonstrates:

Strong understanding of statistical foundations

Ability to implement mathematical logic manually

Practical use of probability and simulation

Importance of sample size in data analysis