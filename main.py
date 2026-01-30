#!/usr/bin/env python3
"""
A simple hello world program
"""

def greet(name="World"):
    """Return a greeting message"""
    return f"Hello, {name}!"

def main():
    """Main entry point"""
    print(greet())
    print("This is a test project for demonstration purposes.")
    return 0

if __name__ == "__main__":
    exit(main())
