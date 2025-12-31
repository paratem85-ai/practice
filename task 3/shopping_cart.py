def main():
    print("=== Shopping Cart Program ===")
    print("Enter 'done' as product name to finish")
    print("-" * 30)
    
    # Dictionary to store products and prices
    cart = {}
    
    while True:
        # Get product name
        product = input("\nEnter product name: ").strip()
        
        # Check if user wants to finish
        if product.lower() == 'done':
            break
            
        # Get product price with validation
        while True:
            try:
                price = float(input(f"Enter price for {product}: "))
                if price < 0:
                    print("Price cannot be negative. Please try again.")
                    continue
                break
            except ValueError:
                print("Invalid input. Please enter a valid number for price.")
        
        # Add to cart
        cart[product] = price
        print(f"Added {product} - ${price:.2f} to cart.")
    
    # Calculate total
    total = sum(cart.values())
    
    # Display bill
    print("\n" + "=" * 40)
    print("YOUR BILL".center(40))
    print("=" * 40)
    print(f"{'Product':<30} {'Price':>8}")
    print("-" * 40)
    
    # Print each item
    for product, price in cart.items():
        print(f"{product:<30} ${price:>7.2f}")
    
    print("-" * 40)
    print(f"{'TOTAL':<30} ${total:>7.2f}")
    print("=" * 40)
    print("Thank you for shopping with us!")

if __name__ == "__main__":
    main()
