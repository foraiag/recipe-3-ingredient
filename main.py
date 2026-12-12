LINE = 'Brown butter until nutty, whisk in miso, fold through barely-set scrambled eggs — salty, silky, tastes like a $28 hotel brunch.'

def main():
    assert 1 <= len(LINE) <= 160
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        import os
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
