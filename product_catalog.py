from product_data import products
# TODO: Step 1 - Print out the products to see the data that you are working with.

for product in products[:4]:
    print(product)

# TODO: Step 2 - Create a list called customer_preferences and store the user preference in this list.

customer_preferences = []

response = ""
while response != "N":
    print("Input a preference:")
    preference = input()
    # Add the customer preference to the list
    customer_preferences.append(preference)

    response = input("Do you want to add another preference? (Y/N): ").upper()

print("\nCustomer Preferences Collected:")
print(customer_preferences)
  

# TODO: Step 3 - Convert customer_preferences list to set to eliminate duplicates.

customer_preferences = set(customer_preferences)

print("\nCustomer Preferences Converted to Set (No Duplicates):")
print(customer_preferences)

# TODO: Step 4 - Convert the product tags to sets in order to allow for faster comparisons.
converted_products = []

for product in products:
    converted_product = {
        "name": product["name"],
        "tags": set(product["tags"])   # this convert the list to a set
    }
    converted_products.append(converted_product)

print("\nConverted Products (first 4):")
for p in converted_products[:4]:
    print(p)


# TODO: Step 5 - Write a function to calculate the number of matching tags
def count_matches(product_tags, customer_tags):
    '''
    Args:
        product_tags (set): A set of tags associated with a product.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        int: The number of matching tags between the product and customer.
    '''
    return len(product_tags & customer_tags)


# TODO: Step 6 - Write a function that loops over all products and returns a sorted list of matches
def recommend_products(products, customer_tags):
    '''
    Args:
        products (list): A list of product dictionaries.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        list: A list of products containing product names and their match counts.
    '''
    recommendations = []
    for product in products:
        match_count = count_matches(product['tags'], customer_tags)
        recommendations.append({"name": product["name"], "matches": match_count})
    
    # Sort the recommendations by match count in descending order
    recommendations.sort(key=lambda x: x["matches"], reverse=True)
    return recommendations



# TODO: Step 7 - Call your function and print the results

recommendations = recommend_products(converted_products, customer_preferences)
print("\nProduct Recommendations:")
for rec in recommendations[:4]:
    print(f"Product: {rec['name']}, Matches: {rec['matches']}")

# DESIGN MEMO (write below in a comment):
# 1. What core operations did you use (e.g., intersections, loops)? Why?
# 2. How might this code change if you had 1000+ products?

# The core operations that I used in this assignment were loops and intersections. The specific loop that I used a lot of was the time was a for loop because it goes through each product in the catalog and allows the program to individually assess every item for its compatibility with the customer's preferences.
# For the intersections I used the set intersection operation because it was a key component within the count_matches function. It helped find and count the number of common tags between a product's tag set and the customer's preference set.
# For the 1000+ items I would say the code wouldn’t change but it would be pretty slow when looking at all the items. But to change it you could create a special index for an efficient method for the large amount of products being stored.
# I found an index on the internet called an inverted index where you can create a map where each unique tag points to a list of all the products that have that tag. This would be good because instead of checking every single product for a given tag it will allow you to directly look up a tag and immediately see which products have it.
# This would be a much faster way to sort and find data about each customer’s preferences and item compatibility. 
