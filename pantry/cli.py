import argparse
from .core import add_item, list_items, upcoming_items


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="pantry", description="Track pantry items and expiries")
    sub = p.add_subparsers(dest="cmd", required=True)

    addp = sub.add_parser("add", help="Add a pantry item")
    addp.add_argument("name")
    addp.add_argument("expiry", help="YYYY-MM-DD")
    addp.add_argument("--qty", type=float, default=1)

    listp = sub.add_parser("list", help="List items")
    listp.add_argument("--soon", type=int, default=None, help="Days until expiry")

    return p


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.cmd == "add":
        add_item(args.name, args.expiry, args.qty)
    elif args.cmd == "list":
        if args.soon is not None:
            items = upcoming_items(args.soon)
        else:
            items = list_items()
        for it in items:
            print(f"{it['name']} | {it['expiry']} | qty={it['qty']}")


if __name__ == "__main__":
    main()

