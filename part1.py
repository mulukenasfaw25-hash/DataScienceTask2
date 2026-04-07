class StatEngine:
    def __init__(self, data):
        # Check empty input
        if not data:
            raise ValueError("Error: Dataset is empty.")

        # Clean data (keep only numeric values)
        cleaned_data = []
        for item in data:
            if isinstance(item, (int, float)):
                cleaned_data.append(item)
            else:
                raise TypeError(f"Invalid data type detected: {item}")

        if len(cleaned_data) == 0:
            raise ValueError("Error: No valid numeric data found.")

        self.data = cleaned_data

    # =========================
    # 1. CENTRAL TENDENCY
    # =========================

    def get_mean(self):
        return sum(self.data) / len(self.data)

    def get_median(self):
        sorted_data = sorted(self.data)
        n = len(sorted_data)
        mid = n // 2

        if n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2
        else:
            return sorted_data[mid]

    def get_mode(self):
        frequency = {}

        for num in self.data:
            frequency[num] = frequency.get(num, 0) + 1

        max_freq = max(frequency.values())

        if max_freq == 1:
            return "No mode (all values are unique)"

        modes = []
        for key, value in frequency.items():
            if value == max_freq:
                modes.append(key)

        return modes

    # =========================
    # 2. DISPERSION
    # =========================

    def get_variance(self, is_sample=True):
        n = len(self.data)

        if n < 2 and is_sample:
            raise ValueError("Sample variance requires at least 2 data points.")

        mean = self.get_mean()

        squared_diffs = []
        for x in self.data:
            squared_diffs.append((x - mean) ** 2)

        if is_sample:
            return sum(squared_diffs) / (n - 1)
        else:
            return sum(squared_diffs) / n

    def get_standard_deviation(self, is_sample=True):
        return self.get_variance(is_sample) ** 0.5

    # =========================
    # 3. OUTLIER DETECTION
    # =========================

    def get_outliers(self, threshold=1):
        mean = self.get_mean()
        std = self.get_standard_deviation()

        if std == 0:
            return []

        outliers = []

        for x in self.data:
            z_score = abs((x - mean) / std)
            if z_score > threshold:
                outliers.append(x)

        return outliers


# =========================
# MAIN PROGRAM (USER INPUT)
# =========================

if __name__ == "__main__":
    try:
        input_data = input("Enter numbers separated by space: ")

        # Convert input to list of floats
        data = list(map(float, input_data.split()))

        engine = StatEngine(data)

        
        print("Mean:", engine.get_mean())
        print("Median:", engine.get_median())
        print("Mode:", engine.get_mode())
        print("Variance (Sample):", engine.get_variance())
        print("Variance (Population):", engine.get_variance(is_sample=False))
        print("Standard Deviation:", engine.get_standard_deviation())
        print("Outliers:", engine.get_outliers())

    except Exception as e:
        print("Error:", e)