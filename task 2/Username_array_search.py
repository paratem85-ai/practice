def search_username(usernames, target_username):
    """
    Search for a username in the array and return its index if found, -1 otherwise.
    
    Args:
        usernames (list): List of registered usernames
        target_username (str): Username to search for
        
    Returns:
        int: Index of the username if found, -1 if not found
    """
    try:
        return usernames.index(target_username)
    except ValueError:
        return -1

def main():
    # Storing usernames in an array
    registered_users = ["alice", "bob", "charlie", "dave", "eve"]
    
    # Example usage
    username_to_find = "charlie"
    result = search_username(registered_users, username_to_find)
    
    if result != -1:
        print(f"Username '{username_to_find}' found at index {result}")
    else:
        print(f"Username '{username_to_find}' not found")

if __name__ == "__main__":
    main()