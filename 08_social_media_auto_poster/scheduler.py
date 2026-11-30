from apscheduler.schedulers.blocking import BlockingScheduler
from datetime import datetime
from storage import load_data, save_data, append_history
from poster import poster
from logger import logger


def _fire(item, data_file):
    ok, result = poster(item["text"])

    append_history({
        "id": item["id"],
        "text": item["text"],
        "attempted_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": "success" if ok else "failed",
        "url": result if ok else None,
        "error": None if ok else result,
    })

    if ok:
        items = load_data(data_file)
        for q in items:
            if q["id"] == item["id"]:
                q["status"] = "posted"
                break
        save_data(items, data_file)
        logger.info("Posted %s: %s", item["id"], result)
    else:
        logger.warning("Failed %s: %s", item["id"], result)


def _set_alarm(item, scheduler, data_file):
    when = datetime.strptime(item["scheduled_at"], "%Y-%m-%d %H:%M")
    scheduler.add_job(
        _fire,
        trigger="date",
        run_date=when,
        args=[item, data_file],
        id=item["id"],
    )


def run_scheduler(data_file):
    scheduler = BlockingScheduler()
    data = load_data(data_file)

    count = 0
    for item in data:
        if item["status"] == "pending":
            _set_alarm(item, scheduler, data_file)
            count += 1

    logger.info("Scheduler started with %d pending items", count)
    scheduler.start()