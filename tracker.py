"""Store application decisions locally using SQLite."""
import argparse
import json
import sqlite3

STATES = ("not applied", "applied", "missed")

def init(db):
    db.execute("""CREATE TABLE IF NOT EXISTS applications (
        id TEXT PRIMARY KEY, title TEXT NOT NULL,
        status TEXT NOT NULL CHECK(status IN ('not applied','applied','missed')),
        updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
    )""")
    db.commit()

def add(db, id, title):
    if not id.strip() or not title.strip():
        raise ValueError("ID and title required")
    with db:
        db.execute("INSERT INTO applications(id,title,status) VALUES (?,?,?)", (id,title,"not applied"))

def change(db, id, status):
    if status not in STATES:
        raise ValueError("Invalid status")
    with db:
        cursor = db.execute("UPDATE applications SET status=?,updated_at=CURRENT_TIMESTAMP WHERE id=?", (status,id))
        if cursor.rowcount != 1:
            raise KeyError(id)

def entries(db):
    return [dict(zip(("id","title","status","updated_at"), row))
            for row in db.execute("SELECT id,title,status,updated_at FROM applications ORDER BY id")]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database")
    commands = parser.add_subparsers(dest="command", required=True)
    a = commands.add_parser("add")
    a.add_argument("id")
    a.add_argument("title")
    s = commands.add_parser("status")
    s.add_argument("id")
    s.add_argument("state", choices=STATES)
    commands.add_parser("list")
    args = parser.parse_args()
    db = sqlite3.connect(args.database)
    try:
        init(db)
        if args.command == "add":
            add(db,args.id,args.title)
        elif args.command == "status":
            change(db,args.id,args.state)
        else:
            print(json.dumps(entries(db),indent=2))
    finally:
        db.close()

if __name__ == "__main__":
    main()
