# Assignment 7 - 

# Dictionary that stores population data for multiple regions (in millions)
popData = {
    'CA': 39.5, 'TX': 30.0, 'FL': 22.2, 'NY': 19.8, 'PA': 13.0,
    'IL': 12.8, 'OH': 11.8, 'GA': 10.9, 'NC': 10.7, 'MI': 10.1
}

# -----------------------------------------------------------
# Function Definition
# -----------------------------------------------------------
def retrieve_pop(region_code, data_dict):

    # Check if the code exists in the dictionary
    if region_code in data_dict:
        return data_dict[region_code]
    else:
        return None


# -----------------------------------------------------------
# Main Function
# -----------------------------------------------------------
def main():
   
    # Get the list of all valid region codes
    valid_codes = list(popData.keys())

    # Loop control variable
    while True:
        # Prompt the user for input
        user_input = input("Please enter a country code: ")

        # Remove extra spaces(.strip()) and convert to uppercase(.upper())
        region_code = user_input.strip().upper()

        # Look up population using our function
        population = retrieve_pop(region_code, popData)

        # Check if found
        if population is not None:
            # Valid region found
            print(f"{region_code} population = {population}")
            break  # Exit loop since user entered valid code
        else:
            # Invalid region code entered
            print(f"Error: '{region_code}' not recognized. Valid codes: {', '.join(valid_codes)}")

            # Ask user if they want to try again
            retry = input("Would you like to try again? (yes/no): ").strip().lower()

            if retry in ('no', 'n'):
                print("Program terminated.")
                break  # Exit the loop and end program
            # Otherwise, loop continues for another attempt


# -----------------------------------------------------------
# Run the program
# -----------------------------------------------------------
if __name__ == "__main__":
    main()
