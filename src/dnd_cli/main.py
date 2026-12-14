import traceback

def main():
    from dnd_cli.cli import launch_cli
    launch_cli()

if __name__ == "__main__":
    try:
        main()
    except BaseException:
        print("\nAn unexpected error occurred:")
        traceback.print_exc()
    finally:
        input("\nPress Enter to exit...")