#!/usr/bin/env python3
"""JSON -> CSV UTF-8; tablica roles jest polem JSON w CSV."""
import argparse
import csv
import json

def convert(source, destination):
    with open(source, encoding='utf-8') as stream:
        users = json.load(stream)['users']
    with open(destination, 'w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=['id', 'name', 'email', 'roles'])
        writer.writeheader()
        for user in users:
            writer.writerow({**{key: user[key] for key in ['id', 'name', 'email']},
                             'roles': json.dumps(user['roles'], ensure_ascii=False)})

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source'); parser.add_argument('destination')
    args = parser.parse_args()
    convert(args.source, args.destination)
