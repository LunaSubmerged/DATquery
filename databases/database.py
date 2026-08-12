import requests
import csv

from io import StringIO


class Database:
    def __init__(self, url):
        self.url = url
        self.dictionary = {}

    def refresh_db(self):

        dat = requests.get(self.url)
        print("Final URL:", dat.url)
        print("Status:", dat.status_code)

        retries = 0
        failure = dat.status_code == 400
        print("failure is " + str(failure))

        while retries < 10 and failure:
            dat = requests.get(self.url)
            print("retry " + str(retries))
            print("status code is " + str(dat.status_code))
            retries += 1
            failure = dat.status_code == 400


        dat.encoding = "utf-8"
        csv_file = StringIO(dat.text)
        reader = csv.DictReader(csv_file)
        rows = list(reader)
        self._process_rows(rows)

    def _process_rows(self, rows):
        for row in rows:
            self._build_dictionary(row)

    def _build_dictionary(self, row):
        pass
