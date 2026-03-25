import streamlit as st
import itertools

st.set_page_config(page_title="Combination Finder", layout="centered")

st.title("🔢 Combination Finder Tool")
st.write("Find a combination of numbers that adds exactly to a target value.")

# Input numbers
numbers_input = st.text_area(
    "Enter numbers (comma-separated)",
    "540.25, 635.72, 1936, 125.49, 1135.47, 1687.4, 387.2, 493.24, 1236.75, 2289.67, 2524.2, 3427.5"
)

# Target input
target = st.number_input("Enter target value", value=7530.06)

# Button
if st.button("Find Combination"):
    try:
        nums = [float(x.strip()) for x in numbers_input.split(",")]
        solutions = []

        with st.spinner("Searching combinations..."):
            for r in range(1, len(nums) + 1):
                for comb in itertools.combinations(nums, r):
                    if abs(sum(comb) - target) < 1e-6:
                        solutions.append(comb)

        if solutions:
            st.success(f"Found {len(solutions)} solution(s)!")
            for sol in solutions:
                st.write(" + ".join([f"{x:.2f}" for x in sol]), f"= {target:.2f}")
        else:
            st.error("No combination found.")

    except Exception as e:
        st.error(f"Error: {e}")

st.markdown("---")
st.caption("Built for internal office use – no coding required for users 🚀")
