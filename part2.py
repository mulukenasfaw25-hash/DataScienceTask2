import random

def simulate_crashes(days):
    crashes = 0

    for _ in range(days):
        # Random number between 0 and 1
        if random.random() < 0.045:  # 4.5% probability
            crashes += 1

    return crashes / days



# MAIN PROGRAM


if __name__ == "__main__":
    print("Server Crash Simulation")
    print("Given Theoretical Probability = 0.045 (4.5%)\n")

    try:
        # User inputs number of simulations
        user_input = input("Enter number of days(space separated): ")
        days_list = list(map(int, user_input.split()))

        print("\nSimulation Results")

        for d in days_list:
            prob = simulate_crashes(d)
            print(f"Days: {d} → Simulated Probability: {prob:.5f}")

    
        # INTERPRETATION 

        print("\nInterpretation")
        print("According to the Law of Large Numbers:")
        print("- As the number of days increases, the simulated probability")
        print("  gets closer to the theoretical probability (0.045).")
        print("- Small sample sizes (e.g., 30 days) can give misleading results.")
        print("- Large sample sizes (e.g., 10,000 days) are more reliable.")

    except Exception as e:
        print("Error:", e)