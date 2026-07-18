

print("\nMatch case statement example:")
status_code=404
match status_code:
    case 200:
        print("OK")
    case 404:
        print("Not found")
    case 500:
        print("server error")
    case _:
        print("Unknown status code")
