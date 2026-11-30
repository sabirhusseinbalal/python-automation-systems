import argparse
from datetime import datetime
from config import DATA_DIR, QUEUE_FILE
from storage import load_data, save_data, append_history
from poster import poster
from scheduler import run_scheduler


def _next_id(items):
    max_num = 0
    for item in items:
        try:
            num = int(item["id"].split("_")[1])
            if num > max_num:
                max_num = num
        except (IndexError, ValueError):
            continue
    return f"post_{max_num + 1:03d}"


def cmd_post_now(args):
    ok, result = poster(args.text)

    append_history({
        "id": f"immediate_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
        "text": args.text,
        "attempted_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": "success" if ok else "failed",
        "url": result if ok else None,
        "error": None if ok else result,
    })

    if ok:
        print(f"Posted: {result}")
    else:
        print(f"Failed: {result}")


def cmd_schedule(args):
    try:
        datetime.strptime(args.at, "%Y-%m-%d %H:%M")
    except ValueError:
        print(f"Error: --at must be 'YYYY-MM-DD HH:MM', got '{args.at}'")
        return

    items = load_data(QUEUE_FILE)
    new_item = {
        "id": _next_id(items),
        "text": args.text,
        "scheduled_at": args.at,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "status": "pending",
    }
    items.append(new_item)
    save_data(items, QUEUE_FILE)
    print(f"Scheduled {new_item['id']} for {args.at}")


def cmd_list(args):
    items = load_data(QUEUE_FILE)
    pending = [i for i in items if i["status"] == "pending"]
    if not pending:
        print("No pending posts.")
        return
    for item in pending:
        preview = item["text"][:50]
        print(f"{item['id']} | {item['scheduled_at']} | {preview}")


def cmd_remove(args):
    items = load_data(QUEUE_FILE)
    filtered = [i for i in items if i["id"] != args.id]
    if len(filtered) == len(items):
        print(f"No post found with id '{args.id}'")
        return
    save_data(filtered, QUEUE_FILE)
    print(f"Removed {args.id}")


def cmd_run(args):
    run_scheduler(QUEUE_FILE)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="social-media-auto-poster",
        description="Social media auto poster (Mastodon)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_post = sub.add_parser("post-now", help="Post text immediately.")
    p_post.add_argument("text", help="The post text")
    p_post.set_defaults(func=cmd_post_now)

    p_schedule = sub.add_parser("schedule", help="Schedule a post for later.")
    p_schedule.add_argument("text", help="The post text")
    p_schedule.add_argument("--at", required=True, help="Format: YYYY-MM-DD HH:MM")
    p_schedule.set_defaults(func=cmd_schedule)

    p_list = sub.add_parser("list", help="List pending scheduled posts.")
    p_list.set_defaults(func=cmd_list)

    p_remove = sub.add_parser("remove", help="Remove a scheduled post by id.")
    p_remove.add_argument("id", help="Post id, e.g. post_001")
    p_remove.set_defaults(func=cmd_remove)

    p_run = sub.add_parser("run", help="Start the scheduler loop.")
    p_run.set_defaults(func=cmd_run)

    return parser


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()