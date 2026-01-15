from Storage import load_data, save_data

def main():
    data = load_data()
    print("Assignment Tracker")
    print("Loaded Data:\n", data)

    save_data(data)

if __name__ == "__main__":
    main()