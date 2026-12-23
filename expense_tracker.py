import argparse


def main():
    parser = argparse.ArgumentParser()
    subcomandos = parser.add_subparsers(dest='comando', required=True)
    
    add = subcomandos.add_parser('add')
    add.add_argument('--description', required=True)
    add.add_argument('--amount', required=True, type=float)
    
    args = parser.parse_args()
    
    print(f"{args.comando} {args.description} {args.amount}")


if __name__ == "__main__":
    main()